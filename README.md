I checked the actual repository structure and `main.py`. The project is a real-time webcam-based health monitor using MediaPipe/OpenCV, with blink detection, fatigue scoring, posture detection/calibration, alerts, a fatigue graph, auto-pause when the face is lost, and keyboard controls. 

Replace your current `README.md` with this:

```markdown
# 👁️ Eye Blink & Posture Health Monitor

A real-time computer vision application that monitors **eye blinking, fatigue, and sitting posture** through a webcam.

The system uses **MediaPipe Face Mesh + OpenCV** to analyze facial landmarks and provide real-time feedback while you work or study. It tracks blink activity, estimates fatigue, detects poor posture, provides alerts, and visualizes fatigue trends directly on the camera feed.

## ✨ Features

- 👁️ **Real-Time Blink Detection**
  - Detects eye blinks using facial landmarks.
  - Tracks blink activity over time.
  - Monitors eye-closure events.

- 🧠 **Fatigue Monitoring**
  - Calculates a fatigue score from blink and eye-closure activity.
  - Displays a real-time fatigue score from `0–100`.
  - Tracks fatigue trends.
  - Displays a fatigue history graph.

- 🪑 **Posture Detection**
  - Uses facial/body landmarks to analyze sitting posture.
  - Detects poor posture in real time.
  - Supports personal posture calibration.
  - Provides an alert when bad posture is detected.

- 🔔 **Smart Reminders**
  - Adaptive fatigue reminders.
  - Posture alerts.
  - Configurable alert volume.
  - Silent/mute mode.

- ⏸️ **Automatic Pause**
  - Automatically pauses monitoring when the user's face is not detected for a configurable period.
  - Resumes automatically when the face is detected again.

- 📊 **Live Monitoring Interface**
  - Monitoring status
  - Posture status
  - Fatigue score
  - Fatigue trend graph
  - Face detection status
  - Compact/minimal display mode

- ⌨️ **Keyboard Controls**
  - Quick controls directly from the monitoring window.

## 🧠 How It Works

The application processes webcam frames continuously and passes them through a MediaPipe Face Mesh detector.

```text
Webcam
   │
   ▼
OpenCV Frame Capture
   │
   ▼
MediaPipe Face Mesh
   │
   ├──────────────► Eye Landmarks
   │                    │
   │                    ▼
   │              Blink Detection
   │                    │
   │                    ▼
   │              Fatigue Analysis
   │
   └──────────────► Face/Posture Landmarks
                        │
                        ▼
                  Posture Detection
                        │
                        ▼
                 Alerts & Feedback
```

The main application coordinates separate modules for:

- Camera input
- Face landmark detection
- Blink detection
- Fatigue scoring
- Posture analysis
- Reminders and alerts

This modular structure keeps the computer-vision components separated and easier to maintain.

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python** | Core application |
| **OpenCV** | Webcam capture and real-time UI |
| **MediaPipe** | Face landmark detection |
| **NumPy** | Numerical and landmark processing |
| **Plyer** | Desktop notifications |

## 📁 Project Structure

```text
eye-blink-posture-monitor/
│
├── main.py
├── requirements.txt
├── README.md
├── report.md
│
└── src/
    ├── __init__.py
    ├── blink_detector.py
    ├── camera.py
    ├── face_mesh.py
    ├── fatigue.py
    ├── posture.py
    ├── reminder.py
    └── utils.py
```

### Module Overview

**`main.py`**
- Runs the main monitoring loop.
- Connects the camera, face mesh, blink detector, fatigue analyzer, posture detector, and reminder system.
- Handles the real-time interface and keyboard controls.

**`src/camera.py`**
- Handles webcam initialization, frame capture, and camera release.

**`src/face_mesh.py`**
- Handles MediaPipe Face Mesh processing and facial landmark extraction.

**`src/blink_detector.py`**
- Processes eye landmarks and tracks blink/eye-closure activity.

**`src/fatigue.py`**
- Calculates fatigue scores.
- Maintains fatigue history.
- Determines fatigue trends.

**`src/posture.py`**
- Analyzes posture from detected landmarks.
- Supports posture calibration.

**`src/reminder.py`**
- Handles posture alerts, fatigue reminders, volume settings, and silent mode.

**`src/utils.py`**
- Contains supporting utility functions.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/parineethboyina007/eye-blink-posture-monitor.git
cd eye-blink-posture-monitor
```

### 2. Create a virtual environment

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The project currently requires:

```text
opencv-python
mediapipe
numpy
plyer
```

### 4. Run the application

```bash
python main.py
```

Make sure your webcam is available and accessible to Python.

## 🎮 Controls

| Key | Action |
|-----|--------|
| `S` | Calibrate posture |
| `G` | Toggle fatigue graph |
| `C` | Toggle compact/minimal mode |
| `+` | Increase alert volume |
| `-` | Decrease alert volume |
| `M` | Toggle silent mode |
| `Q` | Quit application |

### Posture Calibration

When the application starts, sit in your normal upright position.

The interface displays:

```text
Sit straight and press S to calibrate posture
```

Press **`S`** while your face is detected to establish your reference posture.

## 📊 Monitoring Interface

The live interface displays:

```text
Eye Blink & Posture Health Monitor

Status: MONITORING
Posture: GOOD
Fatigue: 25/100
Graph: ON
```

A status indicator shows whether the application is actively monitoring or has automatically paused because no face has been detected.

## 🔔 Alerts

The application provides feedback when unhealthy behavior is detected.

### Posture Alert

When poor posture is detected, the application can trigger a posture reminder.

### Fatigue Reminder

Fatigue is periodically calculated from recent blink and eye-closure activity. The reminder system can provide feedback based on the fatigue score and trend.

### Silent Mode

Press:

```text
M
```

to toggle silent mode.

## 🔒 Privacy

The application is designed as a local computer-vision application.

Camera frames are processed by the application for real-time monitoring and are not intentionally uploaded to a remote server by this project.

No account or cloud backend is required to run the application.

> **Note:** Camera access is required for the application to function.

## 🎯 Use Cases

This project can be useful for people who spend long periods working or studying at a computer.

Potential use cases include:

- 💻 Software development
- 📚 Studying
- 🧑‍💻 Remote work
- 🎮 Long computer sessions
- 📝 Online learning
- 🖥️ Digital wellness experiments
- 🔬 Computer vision research and experimentation

## 🧪 Computer Vision Concepts

This project demonstrates practical applications of:

- Facial landmark detection
- Eye landmark extraction
- Blink detection
- Eye-closure tracking
- Real-time video processing
- Posture analysis
- Fatigue estimation
- Event-based alerts
- Personal calibration
- Real-time visualization

## 🔧 Future Improvements

Possible future improvements include:

- [ ] Personalized blink-rate baselines
- [ ] Improved posture classification
- [ ] Distance-from-screen estimation
- [ ] 20-20-20 break reminders
- [ ] Session statistics and reports
- [ ] Historical fatigue analytics
- [ ] Configurable thresholds
- [ ] Multi-user calibration
- [ ] System tray support
- [ ] Cross-platform notification improvements
- [ ] More robust detection under different lighting conditions

## ⚠️ Limitations

This project is intended as a **computer-vision and digital-wellness project**, not as a medical diagnostic system.

Detection accuracy can vary depending on:

- Camera quality
- Lighting conditions
- Face orientation
- Camera position
- Occlusion
- Distance from the camera
- Individual differences in facial features

The fatigue score is an algorithmic estimate based on observed blink and eye-closure behavior and should not be interpreted as a medical measurement.

## 📄 License

This project is open source. See the repository for licensing information.

```
