# src/gestures/gesture_base.py
class GestureBase:
    def update(self, landmarks):
        raise NotImplementedError

    def is_triggered(self):
        return False

    def reset(self):
        pass
