# Hand Gesture Mouse Control

A computer-vision application that uses your webcam and MediaPipe hand tracking to recognize hand gestures in real time, allowing you to control system mouse operations naturally without touching physical hardware.

## Key Features

- **Real-Time Hand Detection:** Tracks hand movement with low latency using a standard webcam feed.
- **Landmark Visualization:** Overlays spatial hand skeletons and tracking points directly on the camera frame.
- **Pinch Gesture Detection:** Measures dynamic distance between the thumb and index finger tip.
- **Gesture-Based Clicking:** Triggers left-click mouse actions automatically when a pinch is detected.

## Tech Stack

- **Language:** Python 3.x
- **Computer Vision:** OpenCV (`opencv-python`)
- **Tracking Framework:** MediaPipe
- **OS Automation:** PyAutoGUI

## Prerequisites

Ensure you have Python installed on your system along with a working webcam:

```bash
python --version
```

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/sonurai2875-ctrl/hand-gesture-mouse-control.git
cd hand-gesture-mouse-control

###2.Install dependencies

python -m pip install -r requirements.txt

###3.Run the application

python hand_mouse.py

### 4. Exit the application

Press `q` in the webcam window to exit.

## Test the pinch distance

From the repository root, run `python -m unittest -v test_gesture` with
Python 3. The tests use synthetic landmarks and only the standard library.
They do not open the webcam, load the model or move the mouse.

## Contributing

Contributions are welcome!

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a Pull Request.
