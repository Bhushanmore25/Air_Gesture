# src/gestures/swipe.py
import time
from collections import deque
from gestures.gesture_base import GestureBase

class SwipeGesture(GestureBase):
    def __init__(self):
        self.positions_x = deque(maxlen=15)
        self.positions_y = deque(maxlen=15)
        self.last_trigger_time = 0
        self.cooldown = 1.5  # seconds
        self.threshold = 0.35  # normalized X movement
        self.triggered_gesture = None

    def update(self, landmarks):
        # Index finger tip landmark (MediaPipe = 8)
        index_tip = landmarks[8]
        x = index_tip.x
        y = index_tip.y

        self.positions_x.append(x)
        self.positions_y.append(y)

        if len(self.positions_x) < self.positions_x.maxlen:
            return
        
        if len(self.positions_y) < self.positions_y.maxlen:
            return

        dx = self.positions_x[-1] - self.positions_x[0]
        dy = self.positions_y[-1] - self.positions_y[0]
        now = time.time()

        if now - self.last_trigger_time < self.cooldown:
            return

        if dx > self.threshold:
            self.triggered_gesture = "SWIPE_RIGHT"
            self.last_trigger_time = now
            self.positions_x.clear()

        elif dx < -self.threshold:
            self.triggered_gesture = "SWIPE_LEFT"
            self.last_trigger_time = now
            self.positions_x.clear()

        elif dy > self.threshold:
            self.triggered_gesture = "SWIPE_DOWN"
            self.last_trigger_time = now
            self.positions_y.clear()

        elif dy < -self.threshold:
            self.triggered_gesture = "SWIPE_UP"
            self.last_trigger_time = now
            self.positions_y.clear()

    def is_triggered(self):
        return self.triggered_gesture is not None

    def get_gesture(self):
        gesture = self.triggered_gesture
        self.triggered_gesture = None
        return gesture
