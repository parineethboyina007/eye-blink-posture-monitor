import time
import numpy as np
import sounddevice as sd
import pyttsx3
import os

# ------------------ GLOBAL STATE ------------------

last_blink_reminder_time = 0
last_posture_reminder_time = 0

volume = 0.8        # 0.1 – 1.0
silent_mode = False

# ------------------ INIT VOICE ENGINE ------------------

try:
    engine = pyttsx3.init()
    engine.setProperty("rate", 165)
    VOICE_AVAILABLE = True
except:
    VOICE_AVAILABLE = False

# ------------------ AUDIO CORE ------------------

def set_volume(v):
    global volume
    volume = max(0.1, min(v, 1.0))
    print(f"[AUDIO] Volume set to {volume}")

def toggle_silent():
    global silent_mode
    silent_mode = not silent_mode
    print(f"[AUDIO] Silent mode: {silent_mode}")
    return silent_mode

def _play_tone(freq=1000, duration=0.4):
    """Beep sound (always plays unless muted)"""
    if silent_mode:
        return

    try:
        fs = 44100
        t = np.linspace(0, duration, int(fs * duration), False)
        tone = np.sin(freq * t * 2 * np.pi)
        sd.play(tone * volume, fs)
        sd.wait()
    except Exception as e:
        print("[AUDIO] sounddevice failed:", e)
        _system_beep()

def _system_beep():
    """macOS fallback (guaranteed)"""
    try:
        os.system("say Alert")
    except:
        pass

def _speak(text):
    """Voice output with flush + fallback"""
    if silent_mode:
        return

    try:
        engine.stop()   # flush queued speech
    except:
        pass

    if VOICE_AVAILABLE:
        try:
            engine.say(text)
            engine.runAndWait()
            return
        except Exception as e:
            print("[VOICE] pyttsx3 failed:", e)

    # macOS fallback
    try:
        os.system(f'say "{text}"')
    except:
        pass

# ------------------ ALERT TYPES ------------------

def blink_alert():
    """
    Eye-blink reminder
    Triggered adaptively (minutes apart)
    """
    _play_tone(freq=900, duration=0.35)
    _speak("Please blink")

def posture_alert():
    """
    Posture reminder
    Triggered periodically while posture stays bad
    """
    global last_posture_reminder_time
    now = time.time()

    POSTURE_INTERVAL = 8  # seconds between posture voice alerts

    # Beep every time (strong feedback)
    _play_tone(freq=1200, duration=0.5)

    # Voice only every POSTURE_INTERVAL seconds
    if now - last_posture_reminder_time >= POSTURE_INTERVAL:
        _speak("Sit straight")
        last_posture_reminder_time = now

# ------------------ ADAPTIVE BLINK REMINDER ------------------

def adaptive_reminder(fatigue_score, trend):
    """
    Adaptive blink reminder based on fatigue.
    Returns True if reminder fired.
    """
    global last_blink_reminder_time
    now = time.time()

    # -------- Adaptive cooldown --------
    if fatigue_score < 30:
        cooldown = 180
    elif fatigue_score < 60:
        cooldown = 120
    elif fatigue_score < 80:
        cooldown = 60
    else:
        cooldown = 30

    if trend == "rising":
        cooldown = max(20, cooldown // 2)

    # -------- Cooldown check --------
    if now - last_blink_reminder_time < cooldown:
        return False

    blink_alert()
    last_blink_reminder_time = now
    return True