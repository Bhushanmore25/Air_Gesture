# src/engine/gesture_engine.py
from gestures.swipe import SwipeGesture
from gestures.open_palm import OpenPalm

class GestureEngine:
    def __init__(self):
        self.gestures = [
            SwipeGesture(),
            OpenPalm()
        ]

    def process(self, landmarks):
        for gesture in self.gestures:
            gesture.update(landmarks)

            if gesture.is_triggered():
                return gesture.get_gesture()

        return None

