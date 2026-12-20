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
