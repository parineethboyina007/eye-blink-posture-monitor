import time
from collections import deque

class FatigueScore:
    def __init__(self, max_points=30):
        self.start_time = time.time()
        self.history = deque(maxlen=max_points)

    def compute(self, blinks_last_min, eye_closed_events):
        elapsed_minutes = max((time.time() - self.start_time) / 60, 1)

        # Blink deficit (0–40)
        expected_blinks = 15
        blink_deficit = max(expected_blinks - blinks_last_min, 0)
        blink_score = min((blink_deficit / expected_blinks) * 40, 40)

        # Eye closure stress (0–30)
        closure_score = min(eye_closed_events * 2, 30)

        # Continuous usage (0–30)
        time_score = min(elapsed_minutes * 2, 30)

        fatigue = int(blink_score + closure_score + time_score)
        fatigue = min(fatigue, 100)

        self.history.append(fatigue)
        return fatigue

    def get_history(self):
        return list(self.history)

    def get_trend(self):
        if len(self.history) < 3:
            return "stable"

        recent = self.history[-3:]
        if recent[2] > recent[0] + 5:
            return "rising"
        elif recent[2] < recent[0] - 5:
            return "falling"
        else:
            return "stable"