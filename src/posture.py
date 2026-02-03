class PostureDetector:
    def __init__(self):
        self.baseline_diff = None
        self.bad_frames = 0
        self.good_frames = 0

    def calibrate(self, landmarks, w, h):
        nose = landmarks[1]
        left_ear = landmarks[234]
        right_ear = landmarks[454]

        nose_y = nose.y * h
        ear_y = ((left_ear.y + right_ear.y) / 2) * h

        self.baseline_diff = nose_y - ear_y
        print("[POSTURE] Calibrated baseline:", self.baseline_diff)

    def analyze(self, landmarks, w, h):
        if self.baseline_diff is None:
            return "GOOD"  # default until calibrated

        nose = landmarks[1]
        left_ear = landmarks[234]
        right_ear = landmarks[454]

        nose_y = nose.y * h
        ear_y = ((left_ear.y + right_ear.y) / 2) * h

        current_diff = nose_y - ear_y
        deviation = current_diff - self.baseline_diff

        # Threshold relative to YOU
        if deviation > 8:
            self.bad_frames += 1
            self.good_frames = 0
        else:
            self.good_frames += 1
            self.bad_frames = 0

        if self.bad_frames >= 6:
            return "BAD"
        if self.good_frames >= 6:
            return "GOOD"

        return "GOOD"