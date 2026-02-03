from src.utils import eye_aspect_ratio

class BlinkDetector:
    def __init__(self, threshold=0.25, consecutive_frames=3):
        self.threshold = threshold
        self.consecutive_frames = consecutive_frames
        self.frame_counter = 0
        self.blinks = 0
        self.eye_closed_events = 0

    def update(self, left_eye, right_eye):
        ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2.0

        if ear < self.threshold:
            self.frame_counter += 1
        else:
            if self.frame_counter >= self.consecutive_frames:
                self.blinks += 1
                self.eye_closed_events += 1
            self.frame_counter = 0

        return self.blinks