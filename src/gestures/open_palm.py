from collections import deque
from gestures.gesture_base import GestureBase

class OpenPalm(GestureBase):
    def __init__(self):
        self.positions_y = deque(maxlen=15)
        self.threshold = 0.08  # normalized value (IMPORTANT)
        self.triggered_gesture = None

    def update(self, landmarks):
        if not landmarks:
            return

        # MediaPipe NormalizedLandmark → use .y
        ref_y = landmarks[0].y  # wrist

        self.positions_y.append(ref_y)

        if len(self.positions_y) < self.positions_y.maxlen:
            return

        dy = self.positions_y[-1] - self.positions_y[0]

        if dy > self.threshold:
            self.triggered_gesture = "CLOSE_PALM"
            self.positions_y.clear()

        elif dy < -self.threshold:
            self.triggered_gesture = "OPEN_PALM"
            self.positions_y.clear()

    def is_triggered(self):
        return self.triggered_gesture is not None

    def get_gesture(self):
        gesture = self.triggered_gesture
        self.triggered_gesture = None
        return gesture
