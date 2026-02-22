# src/core/hand_tracker.py
import cv2
import mediapipe as mp

class HandTracker:
    def __init__(self, max_hands=2, detection_conf=0.5, tracking_conf=0.5):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_conf,
            min_tracking_confidence=tracking_conf
        )
        self.drawer = mp.solutions.drawing_utils
        self.results = None

    def process(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(rgb)

        if not self.results.multi_hand_landmarks:
            return None

        for hand_landmarks in self.results.multi_hand_landmarks:
            self.drawer.draw_landmarks(
                frame,
                hand_landmarks,
                self.mp_hands.HAND_CONNECTIONS
            )
        return self.results

    def get_landmarks_list(self, frame, hand_index=0):
        """Convert landmarks to list format [id, x, y] for compatibility with girish.py logic"""
        lm_list = []
        if self.results and self.results.multi_hand_landmarks:
            if hand_index < len(self.results.multi_hand_landmarks):
                my_hand = self.results.multi_hand_landmarks[hand_index]
                h, w, _ = frame.shape
                for id, lm in enumerate(my_hand.landmark):
                    cx = int(lm.x * w)
                    cy = int(lm.y * h)
                    lm_list.append([id, cx, cy])
        return lm_list

    def get_fingers_up(self, lmList):
        fingers = []

        if len(lmList) < 21:
            return [0, 0, 0, 0, 0]

        if lmList[4][1] > lmList[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        tipIds = [8, 12, 16, 20]
        for tip in tipIds:
            if lmList[tip][2] < lmList[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers  
