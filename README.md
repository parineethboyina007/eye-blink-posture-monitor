# 👁️ Eye Blink & Posture Health Monitor

> A real-time computer vision application that monitors **eye blinking, fatigue, and sitting posture** using a webcam.

Built with **Python, OpenCV, and MediaPipe Face Mesh**, the application analyzes facial landmarks in real time to detect blink activity, estimate fatigue, monitor posture, and provide timely alerts while you work or study.

---

## ✨ Features

### 👁️ Real-Time Blink Detection

- Detects eye blinks using facial landmarks
- Tracks blink activity over time
- Monitors eye-closure events
- Uses real-time webcam processing

### 🧠 Fatigue Monitoring

- Calculates a real-time fatigue score from blink and eye-closure activity
- Displays a fatigue score from `0–100`
- Tracks fatigue trends over time
- Provides a visual fatigue history graph

### 🪑 Posture Detection

- Analyzes facial/body landmarks to estimate sitting posture
- Detects poor posture in real time
- Supports personalized posture calibration
- Provides alerts when poor posture is detected

### 🔔 Smart Reminders

- Adaptive fatigue reminders
- Posture alerts
- Adjustable alert volume
- Silent/mute mode

### ⏸️ Automatic Pause & Resume

- Automatically pauses monitoring when the face is not detected
- Resumes monitoring when the face becomes visible again
- Prevents unnecessary processing when the user is away

### 📊 Live Monitoring Interface

The application provides a real-time monitoring dashboard showing:

- Monitoring status
- Posture status
- Fatigue score
- Fatigue trend graph
- Face detection status
- Compact/minimal display mode

### ⌨️ Keyboard Controls

Quick controls are available directly from the monitoring window for easy interaction.

---

## 🧠 How It Works

The application continuously captures frames from the webcam and processes them using **MediaPipe Face Mesh** to extract facial landmarks.

These landmarks are then used by separate modules for blink detection, fatigue analysis, and posture monitoring.

```text
                         ┌─────────────────┐
                         │     Webcam      │
                         └────────┬────────┘
                                  │
                                  ▼
                         ┌─────────────────┐
                         │ OpenCV Capture  │
                         └────────┬────────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │ MediaPipe Face Mesh │
                       └──────────┬──────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    │                           │
                    ▼                           ▼
            ┌───────────────┐          ┌─────────────────┐
            │ Eye Landmarks │          │ Face/Posture    │
            │               │          │ Landmarks       │
            └───────┬───────┘          └────────┬────────┘
                    │                           │
                    ▼                           ▼
            ┌───────────────┐          ┌─────────────────┐
            │ Blink         │          │ Posture         │
            │ Detection     │          │ Detection       │
            └───────┬───────┘          └────────┬────────┘
                    │                           │
                    ▼                           │
            ┌───────────────┐                   │
            │ Fatigue       │                   │
            │ Analysis      │                   │
            └───────┬───────┘                   │
                    │                           │
                    └─────────────┬─────────────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │ Alerts & Feedback   │
                       └─────────────────────┘
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python** | Core application logic |
| **OpenCV** | Webcam capture and real-time image processing |
| **MediaPipe Face Mesh** | Facial landmark detection |
| **NumPy** | Numerical and landmark calculations |
| **Plyer** | Desktop notifications and alerts |

---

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

### 📦 Module Overview

| File | Responsibility |
|------|----------------|
| `main.py` | Main application loop and component integration |
| `camera.py` | Webcam initialization and frame capture |
| `face_mesh.py` | MediaPipe Face Mesh processing |
| `blink_detector.py` | Eye landmark processing and blink detection |
| `fatigue.py` | Fatigue scoring and fatigue history |
| `posture.py` | Posture analysis and calibration |
| `reminder.py` | Alerts, reminders, volume, and silent mode |
| `utils.py` | Supporting utility functions |

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/parineethboyina007/eye-blink-posture-monitor.git
cd eye-blink-posture-monitor
```

### 2. Create a Virtual Environment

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

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python main.py
```

> **Note:** Camera access must be enabled for the application to work.

---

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

---

## 🪑 Posture Calibration

The application supports personalized posture calibration.

1. Start the application.
2. Sit in your normal upright position.
3. Make sure your face is clearly visible.
4. Press **`S`** to calibrate your posture.
5. The calibrated position becomes the reference for posture monitoring.

This allows the system to adapt to the user's natural sitting position instead of relying entirely on a fixed posture threshold.

---

## 📊 Monitoring

During operation, the application provides real-time feedback about:

```text
┌─────────────────────────────────┐
│   Eye Blink & Posture Monitor   │
├─────────────────────────────────┤
│ Status   : MONITORING           │
│ Posture  : GOOD                 │
│ Fatigue  : 25 / 100             │
│ Face     : DETECTED              │
│ Graph    : ON                   │
└─────────────────────────────────┘
```

The interface is designed to provide useful feedback without interrupting the user's workflow.

---

## 🔔 Alert System

The application provides alerts when potentially unhealthy patterns are detected.

### Posture Alerts

When poor posture is detected, the application can notify the user to correct their sitting position.

### Fatigue Alerts

The system evaluates recent blink and eye-closure activity to estimate fatigue and can provide reminders when fatigue levels increase.

### Silent Mode

Press:

```text
M
```

to toggle silent mode and disable audible alerts.

---

## 🔒 Privacy

This project is designed as a **local computer vision application**.

- Webcam frames are processed locally by the application.
- No cloud backend is required.
- No account is required to run the application.
- The project does not intentionally upload webcam footage to a remote server.

> **Important:** Camera access is required for real-time monitoring.

---

## 🎯 Use Cases

The project can be used for digital wellness and computer-vision experimentation during:

- 💻 Software development
- 📚 Studying
- 🧑‍💻 Remote work
- 📝 Online learning
- 🖥️ Long computer sessions
- 🔬 Computer vision experimentation

---

## 🧪 Computer Vision Concepts

This project demonstrates practical applications of:

- Facial landmark detection
- Eye landmark extraction
- Blink detection
- Eye-closure tracking
- Real-time video processing
- Posture analysis
- Fatigue estimation
- Personal calibration
- Event-based alerts
- Real-time visualization

---

## 🔮 Future Improvements

- [ ] Personalized blink-rate baselines
- [ ] Improved posture classification
- [ ] Distance-from-screen estimation
- [ ] 20-20-20 break reminders
- [ ] Session statistics
- [ ] Historical fatigue analytics
- [ ] Configurable detection thresholds
- [ ] Multi-user calibration
- [ ] System tray support
- [ ] Improved cross-platform notifications
- [ ] Better detection under varying lighting conditions

---

## ⚠️ Limitations

This project is intended for **computer vision and digital wellness purposes** and is **not a medical diagnostic system**.

Detection accuracy may vary depending on:

- Camera quality
- Lighting conditions
- Face orientation
- Camera position
- Distance from the camera
- Facial occlusion
- Individual facial characteristics

The fatigue score is an algorithmic estimate based on observed blink and eye-closure behavior. It should **not** be interpreted as a medical measurement.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Commit your changes
5. Open a pull request

---

## 📄 License

See the repository for licensing information.

---

## 👨‍💻 Author

### Parineeth Boyina

Computer Science Student interested in **AI, Computer Vision, Software Development, and building practical technology projects**.

**GitHub:**  
https://github.com/parineethboyina007

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ **Star**!

---
