import cv2
import time
import numpy as np

from src.camera import Camera
from src.face_mesh import FaceMeshDetector
from src.blink_detector import BlinkDetector
from src.fatigue import FatigueScore
from src.posture import PostureDetector
from src.reminder import (
    adaptive_reminder,
    posture_alert,
    set_volume,
    toggle_silent
)

# ------------------ CONSTANTS ------------------

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

BLINK_CHECK_INTERVAL = 60
POSTURE_COOLDOWN = 5
FACE_LOST_TIMEOUT = 5
WINDOW_NAME = "Health Monitor"

# ------------------ GRAPH ------------------

def draw_fatigue_graph(frame, history):
    if len(history) < 2:
        return

    graph_h, graph_w = 80, 260
    x0, y0 = 20, 190

    cv2.rectangle(frame, (x0, y0), (x0 + graph_w, y0 + graph_h),
                  (40, 40, 40), -1)

    step = graph_w // (len(history) - 1)

    for i in range(1, len(history)):
        x1 = x0 + (i - 1) * step
        y1 = y0 + graph_h - int(history[i - 1] * graph_h / 100)
        x2 = x0 + i * step
        y2 = y0 + graph_h - int(history[i] * graph_h / 100)
        cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 255), 2)

# ------------------ INIT ------------------

camera = Camera()
detector = FaceMeshDetector()
blink_detector = BlinkDetector()
fatigue = FatigueScore()
posture = PostureDetector()

last_check = time.time()
last_face_time = time.time()
last_posture_alert = 0

fatigue_score = 0
fatigue_trend = "stable"
posture_state = "GOOD"

paused = False
mini_mode = False
posture_episode_active = False
calibrated = False
show_graph = True   # 🔑 GRAPH TOGGLE FLAG

# ------------------ WINDOW ------------------

cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
cv2.resizeWindow(WINDOW_NAME, 520, 380)
cv2.setWindowProperty(WINDOW_NAME, cv2.WND_PROP_TOPMOST, 1)

# ------------------ MAIN LOOP ------------------

while True:
    ret, frame = camera.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = detector.process(rgb)

    h, w, _ = frame.shape
    face_detected = False

    # ---------------- FACE / BLINK / POSTURE ----------------
    if results.multi_face_landmarks:
        face_detected = True
        last_face_time = time.time()
        paused = False

        lm = results.multi_face_landmarks[0].landmark

        left_eye = np.array([(int(lm[i].x * w), int(lm[i].y * h)) for i in LEFT_EYE])
        right_eye = np.array([(int(lm[i].x * w), int(lm[i].y * h)) for i in RIGHT_EYE])

        blink_detector.update(left_eye, right_eye)
        posture_state = posture.analyze(lm, w, h)

        # 🔔 POSTURE ALERT (ONCE PER BAD EPISODE)
        if posture_state == "BAD" and not posture_episode_active:
            if time.time() - last_posture_alert > POSTURE_COOLDOWN:
                posture_alert()
                last_posture_alert = time.time()
                posture_episode_active = True

        if posture_state == "GOOD":
            posture_episode_active = False

    # ---------------- AUTO PAUSE ----------------
    if not face_detected and time.time() - last_face_time > FACE_LOST_TIMEOUT:
        paused = True

    # ---------------- FATIGUE / BLINK ----------------
    if not paused and time.time() - last_check >= BLINK_CHECK_INTERVAL:
        fatigue_score = fatigue.compute(
            blink_detector.blinks,
            blink_detector.eye_closed_events
        )
        fatigue_trend = fatigue.get_trend()
        adaptive_reminder(fatigue_score, fatigue_trend)

        blink_detector.blinks = 0
        blink_detector.eye_closed_events = 0
        last_check = time.time()

    # ---------------- STATUS LED ----------------
    led_color = (0, 255, 0) if not paused else (0, 0, 255)
    cv2.circle(frame, (w - 20, 20), 8, led_color, -1)

    # ---------------- UI ----------------
    cv2.putText(frame, "Eye Blink & Posture Health Monitor",
                (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                (255, 255, 255), 2)

    status_text = "PAUSED (No Face)" if paused else "MONITORING"
    cv2.putText(frame, f"Status: {status_text}",
                (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (0, 0, 255) if paused else (0, 255, 0), 2)

    cv2.putText(frame, f"Posture: {posture_state}",
                (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (0, 255, 0) if posture_state == "GOOD" else (0, 0, 255), 2)

    cv2.putText(frame, f"Fatigue: {fatigue_score}/100",
                (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (255, 255, 0), 2)

    # Graph status
    cv2.putText(frame, f"Graph: {'ON' if show_graph else 'OFF'}",
                (20, 145), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                (0, 255, 0) if show_graph else (150, 150, 150), 1)

    if not calibrated:
        cv2.putText(frame, "Sit straight and press S to calibrate posture",
                    (20, 165), cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (0, 200, 255), 2)

    if show_graph:
        draw_fatigue_graph(frame, fatigue.get_history())

    cv2.putText(frame,
        "[S] Calibrate  [G] Graph  [C] Corner  [+/-] Volume  [M] Mute  [Q] Quit",
        (20, h - 15), cv2.FONT_HERSHEY_SIMPLEX,
        0.5, (200, 200, 200), 1)

    cv2.imshow(WINDOW_NAME, frame)

    # ---------------- KEYS ----------------
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s') and results.multi_face_landmarks:
        posture.calibrate(lm, w, h)
        calibrated = True

    elif key == ord('g'):
        show_graph = not show_graph

    elif key == ord('c'):
        mini_mode = not mini_mode
        if mini_mode:
            cv2.resizeWindow(WINDOW_NAME, 300, 220)
            cv2.moveWindow(WINDOW_NAME, 20, 40)
        else:
            cv2.resizeWindow(WINDOW_NAME, 520, 380)

    elif key == ord('+'):
        set_volume(1.0)
    elif key == ord('-'):
        set_volume(0.4)
    elif key == ord('m'):
        toggle_silent()
    elif key == ord('q'):
        break

# ---------------- CLEANUP ----------------

camera.release()
cv2.destroyAllWindows()