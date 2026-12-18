# AI-Based Contactless Motor Control Using YOLO11 and ESP32

A computer vision project that recognizes hand gestures using a custom-trained YOLO11 model and controls a DC motor and traffic light module through an ESP32.

The system runs on a laptop using its built-in webcam and USB serial communication. No external webcam or Raspberry Pi is required.

**Project Status: Completed and successfully integrated.**

## 1. Project Objectives

- Retrain a YOLO11 object detection model for hand gesture recognition.
- Perform real-time detection using a laptop webcam.
- Translate recognized gestures into physical motor and LED actions.
- Establish serial communication between Python and ESP32.
- Improve motor control responsiveness using non-blocking ESP32 programming.
- Automatically stop the motor when no valid movement gesture is detected or communication is lost.

## 2. Group Members and Task Allocation

| Member | Responsibility | Contribution |
|---|---|---|
| Member 1 | Dataset Preparation | Image sourcing, annotation, class organization and dataset preparation. |
| Member 2 | Model Training and Evaluation | YOLO11 training, validation, performance analysis and model export. |
| Member 3 | Python Application Development | Real-time webcam detection, gesture recognition and USB serial communication. |
| Member 4 | Hardware Implementation | ESP32 programming, MX1508 motor driver, DC motor, traffic lights and wiring. |
| Member 5 | System Integration and Testing | Software and hardware integration, troubleshooting, response time optimization and final prototype testing. |

## 3. System Architecture

```mermaid
flowchart TD
    A[Built-in Laptop Webcam] --> B[Custom YOLO11n Model]
    B --> C[Python Gesture Detection]
    C -->|USB Serial Communication| D[ESP32]
    D --> E[Traffic Light Module]
    D --> F[MX1508 Motor Driver]
    F --> G[TT DC Gear Motor]
```

The laptop webcam captures video frames continuously. The trained YOLO11 model processes the images and identifies the hand gesture. The Python application converts the detected gesture into a control command and transmits it to the ESP32 through USB serial communication.

The ESP32 receives the command and controls the motor direction and corresponding traffic light.

## 4. Hardware and Software Requirements

### Hardware Components

| No. | Component |
|---|---|
| 1 | Laptop with built-in webcam |
| 2 | ESP32 Development Board |
| 3 | ESP32 Expansion Board |
| 4 | MX1508 DC Motor Driver |
| 5 | TT DC Gear Motor |
| 6 | 68 mm Wheel |
| 7 | Traffic Light LED Module |
| 8 | USB Data Cable |
| 9 | Dupont Jumper Wires |
| 10 | Suitable motor power supply |

### Software Requirements

- Python 3.10 or 3.11
- Visual Studio Code
- Arduino IDE
- Ultralytics YOLO11
- OpenCV
- PySerial
- PyTorch

## 5. Hardware Wiring Diagram

![Hardware Wiring Diagram](YOLO11_Wiring_Final.png)

### ESP32 to MX1508 Motor Driver

| ESP32 Pin | MX1508 Pin |
|---|---|
| GPIO 18 | IN1 |
| GPIO 19 | IN2 |
| GND | GND |
| Motor supply | VCC (+) |

### ESP32 to Traffic Light Module

| ESP32 Pin | Traffic Light |
|---|---|
| GPIO 25 | Red LED |
| GPIO 26 | Yellow LED |
| GPIO 27 | Green LED |
| GND | GND |

### MX1508 to TT Motor

| MX1508 Pin | Motor |
|---|---|
| OUT1 | Motor Terminal 1 |
| OUT2 | Motor Terminal 2 |

The laptop communicates with the ESP32 through a USB data cable at a baud rate of 115200.

Verify the actual module pin markings and supply ratings before connecting motor power. The ESP32 and motor driver must share a common ground.

## 6. Dataset Preparation

The group initially investigated public hand gesture datasets from Roboflow.

The final trained YOLO11 model uses a five-class HaGRID dataset configuration, as recorded in the trained model metadata.

Dataset source: [HaGRID – Hand Gesture Recognition Image Dataset](https://github.com/hukenovs/hagrid)

The five detection classes are:

| Class ID | Class Name | Description |
|---|---|---|
| 0 | like | Thumbs up |
| 1 | nogesture | No gesture |
| 2 | ok | OK sign |
| 3 | peace | Peace sign |
| 4 | stop | Open palm |

The exact training subset, image counts and dataset split should be documented using the original training files.

## 7. YOLO11 Model Training

The YOLO11n model was retrained for hand gesture detection.

### Training Configuration

| Parameter | Value |
|---|---|
| Base Model | YOLO11n |
| Task | Object Detection |
| Dataset | HaGRID |
| Epochs | 30 |
| Batch Size | 16 |
| Image Size | 640 × 640 |
| Number of Classes | 5 |
| Training Duration | Approximately 53 minutes 27 seconds |
| Model Output | best.pt |

The trained model is saved as `best.pt`, which is used for real-time gesture detection.

An NCNN model was also exported during model development. However, the final system uses the PyTorch model directly on the laptop.

## 8. Model Performance and Evaluation

The model was evaluated using precision, recall, mAP50 and mAP50–95.

### Training Results

| Performance Metric | Epoch 1 | Epoch 30 |
|---|---|---|
| Precision | 91.41% | 99.21% |
| Recall | 89.25% | 97.89% |
| mAP50 | 93.43% | 98.99% |
| mAP50–95 | 71.28% | 82.92% |

### Training and Validation Loss

| Loss Parameter | Epoch 1 | Epoch 30 |
|---|---|---|
| Training Box Loss | 1.0251 | 0.5879 |
| Training Classification Loss | 2.0553 | 0.2697 |
| Training DFL Loss | 1.0876 | 0.8723 |
| Validation Box Loss | 0.8238 | 0.6523 |
| Validation Classification Loss | 0.7737 | 0.2838 |
| Validation DFL Loss | 0.9805 | 0.8802 |

The results show an improvement in detection performance and a reduction in both training and validation losses.

The supplied test-set evaluation reports an overall mAP50 of 99.1%.

These results are obtained from the supplied model training and evaluation files. Actual real-time performance may vary depending on lighting, camera quality and background conditions.

## 9. Hand Gesture Controls

| Hand Gesture | YOLO Class | Command | Motor Action | Traffic Light |
|---|---|---|---|---|
| 👍 Thumbs Up | like | F | Forward | 🟢 Green |
| ✌️ Peace Sign | peace | R | Reverse | 🟡 Yellow |
| ✋ Open Palm | stop | S | Stop | 🔴 Red |
| 👌 OK Sign | ok | S | Stop | 🔴 Red |
| No Gesture | nogesture | S | Stop | 🔴 Red |
| No Valid Detection | None | S | Stop | 🔴 Red |

The Python application requires three consecutive matching detection frames before activating motor movement.

If no valid movement gesture is detected or conflicting gestures are detected, the application sends a stop command to the ESP32.

## 10. Installation and Setup

### Step 1: Download the Project

Download the repository by selecting:

**Code → Download ZIP**

Extract the ZIP file and open the project folder in Visual Studio Code.

### Step 2: Install Python Libraries

Open the VS Code terminal and run:

```bash
python -m pip install -r requirements.txt
```

Alternatively, install the libraries manually:

```bash
python -m pip install ultralytics opencv-python pyserial
```

### Step 3: Run Simulation Testing

```bash
python main.py --simulate
```

All 15 simulated decision checks passed for the supplied Python application.

This simulation does not require a webcam or ESP32 connection.

### Step 4: Test Real-Time Gesture Detection

Make sure `best.pt` is located in the same folder as `main.py`.

```bash
python main.py --model best.pt --camera 1
```

This runs the AI model in dry-run mode without controlling the physical hardware.

If the webcam does not open, change the camera index from 1 to 0.

### Step 5: Upload ESP32 Firmware

1. Open `ESP32_Motor_Control.ino` using Arduino IDE.
2. Select ESP32 Dev Module or the appropriate board.
3. Select the correct COM port.
4. Upload the program to ESP32.
5. Close Arduino Serial Monitor.
6. Verify LED operation and the communication timeout before enabling motor power.

### Step 6: Run the Complete System

Connect the ESP32 to the laptop using a USB data cable.

Run the following command:

```bash
python main.py --model best.pt --camera 1 --port COM11 --imgsz 320
```

COM11 and camera index 1 were used in the group's prototype. These values may be different on another computer.

To check the available serial ports:

```bash
python -m serial.tools.list_ports
```

Press Q in the camera window to stop the program.

## 11. Motor Response Time Optimization

During initial hardware integration, a delay was observed between removing the hand gesture and the motor stopping.

The ESP32 firmware was optimized to improve the response time by removing blocking delays and implementing continuous serial command processing.

### Improvements Implemented

- Reduced inference image size from 640 to 320.
- Removed blocking delays from ESP32 programming.
- Implemented continuous serial command processing.
- Maintained the motor state during repeated identical commands.
- Implemented a non-blocking 100 ms motor direction-change dead time.
- Implemented a 600 ms communication timeout.
- Automatic stop command when no valid movement gesture is detected.

The final prototype operated successfully after these improvements.

The improvement was observed during live testing; the exact end-to-end response time has not been quantified. Camera processing latency and mechanical motor coasting may still occur.

This project is an educational prototype and is not intended to replace certified industrial safety controls.

## 12. System Testing

| Test Condition | Expected Hardware Response |
|---|---|
| Thumbs Up | Motor forward and green LED |
| Peace Sign | Motor reverse and yellow LED |
| Open Palm | Motor stop and red LED |
| OK Sign | Motor stop and red LED |
| No Gesture | Motor stop and red LED |
| Conflicting Gestures | Stop command |
| Program Shutdown | Stop command sent |
| Serial Communication Loss | Automatic motor stop after the ESP32 timeout |

The group successfully demonstrated real-time hand gesture recognition, USB serial communication and integrated motor control. The remaining fault-condition checks should be documented with actual experimental results.

## 13. Project Demonstration

Demonstration Video: Add the project video link here.

## 14. Project Files

| File | Description |
|---|---|
| main.py | YOLO11 real-time gesture detection and serial communication |
| best.pt | Custom-trained YOLO11n model |
| ESP32_Motor_Control.ino | Final ESP32 motor and LED control program |
| requirements.txt | Required Python libraries |
| YOLO11_Wiring_Final.png | Complete hardware wiring diagram |
| flowchart.mmd | Software operation flowchart |
| report_section.md | Software implementation explanation |
| simulation_results.txt | Simulation testing results |
| README.md | Complete project documentation |

## 15. Applications

Potential applications of the developed system include:

- Contactless motor control
- Human-machine interaction
- Smart home automation
- Assistive technology
- Robotics
- Gesture-based equipment control

## 16. Conclusion

The AI-Based Contactless Motor Control System successfully demonstrates the integration of a custom-trained YOLO11 model with ESP32-based hardware control.

The developed model recognizes hand gestures in real time using the laptop's built-in webcam. The recognized gestures are converted into serial commands, allowing the ESP32 to control the DC motor and traffic light module.

The project provides practical experience in dataset preparation, machine learning, computer vision, embedded systems, hardware programming and system integration.

## 17. References and Acknowledgements

- [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)
- [HaGRID Dataset](https://github.com/hukenovs/hagrid)
- [HaGRID Research Paper](https://arxiv.org/abs/2206.08219)
- [OpenCV](https://opencv.org/)
- [Arduino](https://www.arduino.cc/)

Third-party models, libraries and datasets remain subject to their respective licenses. Redistribution permissions should be confirmed before publishing dataset copies and trained model weights.independently tested. The serial protocol, confidence 0.5, IoU 0.45, three-frame filter and heartbeat interval are proposed design defaults; confirm with Members 2, 4 and 5. The inference approach follows the lecturer's YOLO11 retraining notebook (model.predict, confidence and IoU thresholds, 640 image size), adapted for a local webcam instead of the Colab browser webcam interface.

## Gesture mapping
`like` → F; `peace` → R; `stop`, `ok`, `nogesture` → S. No detection or conflicting gestures also select S. Q is only the local quit key, never a serial command.
