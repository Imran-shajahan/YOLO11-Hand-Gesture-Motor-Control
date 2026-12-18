# Software Implementation 

The Python application is designed to perform real-time hand gesture detection and communicate the recognized gesture to the ESP32 controller. OpenCV captures frames from a USB webcam, and the custom YOLO11 model processes each frame using Ultralytics. The model weights are supplied by Member 2 as best.pt; the application runs directly on a laptop. The initial inference configuration is an image size of 640, a confidence threshold of 0.50 and an IoU threshold of 0.45. Bounding boxes, class names and confidence scores are displayed on the video feed, together with the selected motor command.

The supplied model has five classes: like, nogesture, ok, peace and stop. A thumbs-up (like) gesture produces F, a peace sign produces R, and stop, ok and nogesture produce S. The application requires three consecutive matching frames before enabling movement. Missing, unknown or conflicting detections produce a stop command. PySerial transmits single ASCII command bytes without a newline over USB at 115200 baud. A heartbeat is repeated during detection to support a firmware-side timeout. The ESP32 is responsible for actuating the motor driver and traffic light, enforcing a command timeout and safely reversing the motor.

## Verification
The command-selection logic was verified using 15 simulated input steps, including stable forward and reverse gestures, open palm, missing detections, unknown labels and conflicting gestures. This verifies software decision logic only. Actual detection accuracy, frame rate and hardware response must be measured on the laptop and physical components.

| Test | Expected result | Actual result |
|---|---|---|
| Simulated gesture sequence | All 15 checks pass | Pass (logic simulation only) |
| Webcam: thumbs up | F after three consecutive frames | Pending |
| Webcam: open palm | S immediately | Pending |
| Webcam: peace sign | R after three consecutive frames | Pending |
| No gesture or conflicting gestures | S | Pending |
| Serial disconnect or stalled inference | Firmware timeout stops motor | Pending |
| Direction change | Firmware stops motor before reversing | Pending |

Add real screenshots, measured frame rate and integrated hardware test results before submission.
