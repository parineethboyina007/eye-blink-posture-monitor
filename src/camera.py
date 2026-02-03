import cv2

class Camera:
    def __init__(self):
        # macOS uses AVFoundation
        self.cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

        if not self.cap.isOpened():
            raise RuntimeError(
                "❌ Camera not accessible. "
                "Check macOS Camera Permissions."
            )

        # Force stable resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

    def read(self):
        return self.cap.read()

    def release(self):
        self.cap.release()