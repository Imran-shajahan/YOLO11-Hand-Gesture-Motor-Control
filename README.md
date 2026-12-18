# Member 3 — Python application and real-time AI detection

## Workscope
Load the custom YOLO11 model, detect gestures via webcam, display bounding boxes and confidence, and transmit commands to ESP32. Training is Member 2's responsibility; ESP32 firmware and physical wiring are Member 4's; final system integration and testing are Member 5's.

## Start at home (no hardware or model)
1. Extract this ZIP. Open its folder in VS Code.
2. Use Python 3.10 or 3.11. In a terminal, run `python main.py --simulate`.
3. To prepare webcam inference, create a virtual environment: `python -m venv .venv`. Activate it on Windows Command Prompt with `.venv\Scripts\activate.bat` (or on Linux/macOS with `source .venv/bin/activate`).
4. Install dependencies: `python -m pip install -r requirements.txt`.
5. The supplied `best.pt` from Member 2 is already included alongside `main.py`.
6. Run `python main.py --model best.pt`. This is dry-run: it prints command changes and displays the webcam detections, without touching hardware. Press Q to quit. Try `--camera 1` if needed.

## Integrate with Member 4
Agree on baud 115200, single ASCII bytes, no newline or additional bytes. `F` = forward/green, `S` = stop/red, `R` = reverse/yellow. A command is sent on state change and repeated approximately every 0.2 seconds when inference allows. No valid detection, conflicting gestures, or an unknown class causes STOP. Movement requires three consecutive matching frames. Startup and normal shutdown send STOP. The program checks the model's class names against the supplied five-class HaGRID model.

List serial ports: `python -m serial.tools.list_ports`. Close Arduino Serial Monitor before opening the same port. Example on Windows: `python main.py --model best.pt --port COM4`. Actual port may differ. Raspberry Pi is not required.

IMPORTANT: Member 4 must implement ESP32-side STOP on startup, invalid command, or command timeout (start with 1 second, then validate against actual inference rate), and a safe motor stop/dead time before reversing. The Python app alone cannot ensure stopping if the camera, computer, serial cable or process fails. Test first with LEDs only, then with the motor unloaded and secured. Educational prototype only. A physical disconnect should be available.

## Evidence to capture after running
- Terminal showing the simulated checks.
- Webcam screenshots for each of the three control gestures with bounding boxes and confidence scores.
- Terminal or video showing F/S/R commands and corresponding hardware actions after integration.
- No gesture, multiple conflicting gestures, camera disconnect, serial disconnect and restart tests.
- Record actual FPS and confidence, rather than inventing results.

## Files
- main.py — application and simulation
- requirements.txt — dependencies
- flowchart.mmd — software flowchart (Mermaid)
- report_section.md — draft implementation and test plan
- simulation_results.txt — actual output of logic test performed without hardware

## Status and design decisions
The supplied model is included; its exported metadata confirms like, nogesture, ok, peace and stop. Webcam inference and ESP32 communication have not been independently tested. The serial protocol, confidence 0.5, IoU 0.45, three-frame filter and heartbeat interval are proposed design defaults; confirm with Members 2, 4 and 5. The inference approach follows the lecturer's YOLO11 retraining notebook (model.predict, confidence and IoU thresholds, 640 image size), adapted for a local webcam instead of the Colab browser webcam interface.

## Gesture mapping
`like` → F; `peace` → R; `stop`, `ok`, `nogesture` → S. No detection or conflicting gestures also select S. Q is only the local quit key, never a serial command.
