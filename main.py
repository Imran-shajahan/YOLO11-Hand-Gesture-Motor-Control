"""Member 3: YOLO11 hand gesture detection and USB serial commands."""
import argparse
import time
from pathlib import Path

COMMANDS = {"like": "F", "nogesture": "S", "ok": "S", "peace": "R", "stop": "S"}
ACTIONS = {"F": "FORWARD / GREEN", "S": "STOP / RED", "R": "REVERSE / YELLOW"}


def choose_command(labels):
    """Stop on no detection, unknown labels or conflicting gestures."""
    labels = set(labels)
    if len(labels) != 1:
        return "S"
    return COMMANDS.get(next(iter(labels)), "S")


class GestureFilter:
    """Require consecutive matching frames for movement; stop immediately."""
    def __init__(self, frames=3):
        self.frames = frames
        self.last = "S"
        self.count = 0
        self.output = "S"

    def update(self, raw):
        if raw == "S":
            self.last, self.count, self.output = "S", 0, "S"
            return self.output
        if raw != self.last:
            self.last, self.count, self.output = raw, 1, "S"
        else:
            self.count += 1
        if self.count >= self.frames:
            self.output = raw
        return self.output


class CommandLink:
    """Print in dry-run mode or send single-byte serial commands."""
    def __init__(self, port=None, baud=115200, interval=0.2):
        self.serial = None
        self.last = None
        self.sent_at = -float("inf")
        self.interval = interval
        if port:
            import serial
            self.serial = serial.Serial(port, baud, timeout=0.1, write_timeout=0.5)
            time.sleep(2)  # ESP32 may reset when serial opens

    def send(self, cmd, force=False):
        now = time.monotonic()
        if force or cmd != self.last or now - self.sent_at >= self.interval:
            if self.serial is not None:
                self.serial.write(cmd.encode("ascii"))
            if force or cmd != self.last:
                print(f"TX {cmd}: {ACTIONS[cmd]}", flush=True)
            self.last, self.sent_at = cmd, now

    def close(self):
        try:
            self.send("S", force=True)
        finally:
            if self.serial is not None:
                self.serial.close()


def simulate():
    """No camera, model, third-party libraries or hardware needed."""
    filter_ = GestureFilter(3)
    link = CommandLink()
    scenarios = [([], "S"), (["like"], "S"), (["like"], "S"),
                 (["like"], "F"), (["stop"], "S"),
                 (["peace"], "S"), (["peace"], "S"),
                 (["peace"], "R"), (["like", "peace"], "S"),
                 (["unknown"], "S"), ([], "S"), (["ok"], "S"), (["nogesture"], "S"),
                 (["like", "nogesture"], "S"), (["peace", "stop"], "S")]
    for labels, expected in scenarios:
        actual = filter_.update(choose_command(labels))
        assert actual == expected, (labels, actual, expected)
        print(f"Input: {str(labels):32} Expected: {expected}  Actual: {actual}  PASS")
        link.send(actual)
    link.close()
    print(f"All {len(scenarios)} simulated decision checks passed.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", default="best.pt", help="Custom weights or exported NCNN model directory")
    p.add_argument("--camera", type=int, default=0)
    p.add_argument("--port", help="ESP32 port, e.g. COM4 or /dev/ttyUSB0; omit for dry-run")
    p.add_argument("--baud", type=int, default=115200)
    p.add_argument("--conf", type=float, default=0.5)
    p.add_argument("--iou", type=float, default=0.45)
    p.add_argument("--imgsz", type=int, default=640)
    p.add_argument("--simulate", action="store_true", help="Test logic without any hardware or model")
    args = p.parse_args()
    if args.simulate:
        simulate()
        return
    if not Path(args.model).exists():
        p.error(f"Custom model not found: {args.model}. Obtain best.pt from Member 2 or use --simulate.")
    if not 0 < args.conf <= 1 or not 0 < args.iou <= 1:
        p.error("--conf and --iou must be in (0, 1].")

    import cv2
    from ultralytics import YOLO
    model = YOLO(args.model, task="detect")
    names = model.names
    print(f"Model classes: {names}", flush=True)
    name_set = set(names.values() if isinstance(names, dict) else names)
    if name_set != set(COMMANDS):
        p.error(f"Wrong model classes: {names}. Expected {list(COMMANDS)}.")
    cap = cv2.VideoCapture(args.camera)
    link = None
    filter_ = GestureFilter(3)
    try:
        if not cap.isOpened():
            raise RuntimeError("Cannot open webcam; try --camera 1.")
        link = CommandLink(args.port, args.baud)
        link.send("S", force=True)
        while True:
            ok, frame = cap.read()
            if not ok:
                raise RuntimeError("Webcam frame unavailable.")
            result = model.predict(source=frame, conf=args.conf, iou=args.iou,
                                   imgsz=args.imgsz, verbose=False)[0]
            labels = [result.names[int(i)] for i in result.boxes.cls.tolist()] if result.boxes is not None else []
            cmd = filter_.update(choose_command(labels))
            link.send(cmd)
            display = result.plot()
            color = {"F": (0, 200, 0), "S": (0, 0, 255), "R": (0, 220, 255)}[cmd]
            cv2.putText(display, f"{cmd}: {ACTIONS[cmd]}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, color, 2)
            cv2.putText(display, "SERIAL LIVE" if args.port else "DRY RUN - no hardware", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)
            cv2.imshow("YOLO11 Hand Gesture Motor Control", display)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        try:
            if link is not None:
                link.close()
        finally:
            cap.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
