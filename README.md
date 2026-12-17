# Gesture Control 🖐️
> Real-time gesture-controlled volume and brightness using OpenCV + MediaPipe

## Demo
Control your system volume and screen brightness without touching your keyboard — just one hand in front of a webcam. Windows only.

| Hand | Gesture | Action |
|------|---------|--------|
| Right | Pinch open/close | Volume up/down |
| Left | Pinch open/close | Brightness up/down |

One hand is tracked at a time.

---

## How It Works

1. OpenCV captures the webcam feed in real time
2. MediaPipe detects 21 hand landmarks per hand
3. Pinch distance (thumb tip → index fingertip) is calculated and **normalized against palm size** to make it depth-independent
4. Handedness (left/right) routes the control value to either `pycaw` (volume) or `screen-brightness-control` (brightness)
5. A confidence threshold (>0.8) filters out misclassifications at frame edges

---

## Project Structure

```
GestureControl/
├── main.py                       # entry point
├── requirements.txt
├── src/
│   ├── detection/
│   │   ├── webcam_capture.py     # camera loop + orchestration
│   │   └── hand_detector.py      # MediaPipe wrapper (landmarks, distance, handedness)
│   └── controls/
│       └── system_control.py     # pycaw volume + screen brightness control
└── tests/
    └── test_controls.py          # manual hardware check
```

---

## Installation

> Requires Windows, a webcam and Python 3.12

```bash
git clone https://github.com/SumanGouda/GestureControl.git
cd GestureControl
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## Usage

```bash
python main.py
```

Press `q` to quit the webcam window cleanly.

To check volume and brightness control without the camera, run the command below. It sets your volume to 50% and brightness to 70%.

```bash
python -m tests.test_controls
```

---

## Requirements

```
opencv-python
mediapipe==0.10.18
pycaw
comtypes
screen-brightness-control
numpy<2
```

---

## Known Issues & Fixes

**`AttributeError: module 'mediapipe' has no attribute 'solutions'`**
MediaPipe 0.10.21+ broke the legacy `solutions` API. Pin to `mediapipe==0.10.18`.

**Pinch distance changes when moving hand closer/farther from camera**
Raw pixel distance is perspective-dependent. Fixed by normalizing pinch distance against palm size (wrist to mid-knuckle), making the ratio depth-independent.

**Wrong control fires as hand exits the frame**
MediaPipe occasionally misclassifies handedness at frame edges when detection confidence drops. Fixed by ignoring labels with confidence below 0.8.

---

## Stack

Python 3.12 · OpenCV · MediaPipe 0.10.18 · pycaw · screen-brightness-control

---

## Notes

Screen recording won't capture brightness changes since `screen-brightness-control` adjusts the physical display backlight, not a software overlay. Use a side-by-side recording with the Windows Settings brightness slider to demo it visually.
