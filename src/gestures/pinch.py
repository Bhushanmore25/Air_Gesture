# src/gestures/pinch.py
import time
import cv2
from ui.virtual_keyboard import btn_list
from utils.smoothing import distance
import pyautogui

class PinchGesture:
    def __init__(self, click_delay=0.5, pinch_threshold=20):
        self.last_clicked = 0
        self.click_delay = click_delay
        self.pinch_threshold = pinch_threshold

    def process(self, lm_list, img):
        x1, y1 = lm_list[4][1], lm_list[4][2]
        x2, y2 = lm_list[8][1], lm_list[8][2]
    
        dist = distance(x1, y1, x2, y2)
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
    
        if dist < self.pinch_threshold and time.time() - self.last_clicked > self.click_delay:
            for btn in btn_list:
                x, y = btn.pos
                w, h = btn.size
    
                if x < cx < x + w and y < cy < y + h:
                    pyautogui.write(btn.text.lower())
                    btn.click_time = time.time()
                    self.last_clicked = time.time()
                    # print(f"Clicked: {btn.text}")
                    break

