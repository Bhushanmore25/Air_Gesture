import time
import cv2
class Button():
    def __init__(self, pos, text, size=[100, 100]):
        self.pos = pos
        self.size = size
        self.text = text
        self.click_time = 0

keys = [["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";"],
        ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"]]

btn_list = []
for i in range(len(keys)):
    for j,key in enumerate(keys[i]):
        btn_list.append(Button([125*j+25,125*i+25],key))


def draw_all_btn(img,btn_list):
    wCam, hCam = 1280, 720
    frameReduction=230
    overlay = img.copy()
    for btn in btn_list:
        x, y = btn.pos
        w, h = btn.size
        if time.time() - btn.click_time < 0.2:
            cv2.rectangle(overlay, btn.pos, (x + w, y + h), (0, 255, 0), cv2.FILLED)
        else:
            cv2.rectangle(overlay, btn.pos, (x + w, y + h), (255, 0, 255), cv2.FILLED)
    alpha = 0.5 
    img = cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0)
    for btn in btn_list:
        x, y = btn.pos
        w, h = btn.size
        cv2.putText(img, btn.text, (x + 20, y + 65), cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 4)
        cv2.rectangle(img, (wCam-frameReduction,hCam-frameReduction), (wCam, hCam), (0, 255, 0), 3)
    return img
