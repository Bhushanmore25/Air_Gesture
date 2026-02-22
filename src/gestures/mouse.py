import numpy as np
from utils.smoothing import smooth_mouse_movement, distance
import time
import autopy
import cv2
from actions.action_mapper import handle_mouse_move,handle_mouse_click
##########################
wCam, hCam = 1280, 720
pTime = 0      
frameR = 230  # Frame reduction 
smoothening = 5
##########################

def ClickGesture(fingers,lm_list,img,wScr,hScr):
    x1, y1 = lm_list[8][1], lm_list[8][2]  
    x2, y2 = lm_list[12][1], lm_list[12][2]  
    x4, y4 = lm_list[20][1], lm_list[20][2]  
    if fingers[1] == 1 and fingers[2] == 0 and fingers[4] == 0:
            x3 = np.interp(x1, (frameR, wCam-frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam-frameR), (0, hScr))
            x,y=smooth_mouse_movement(x3,y3)
            handle_mouse_move(x,y)
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
        
    if fingers[1] == 1 and fingers[2] == 1 and fingers[4] == 0:
        dist = distance(x1,y1,x2,y2)
        cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
        cv2.circle(img, ((x1+x2)//2, (y1+y2)//2), 15, (0, 255, 0), cv2.FILLED)
        
        if dist < 40:
            cv2.circle(img, ((x1+x2)//2, (y1+y2)//2), 15, (0, 255, 0), cv2.FILLED)
            handle_mouse_click("left")
            time.sleep(0.3)  
    
    if fingers[1] == 1 and fingers[4] == 1 and fingers[2] == 0:
        dist_pinky = distance(x1,y1,x4,y4)
        cv2.line(img, (x1, y1), (x4, y4), (0, 0, 255), 3)
        cv2.circle(img, ((x1+x4)//2, (y1+y4)//2), 15, (0, 0, 255), cv2.FILLED)
        
        if dist_pinky < 100: 
            cv2.circle(img, ((x1+x4)//2, (y1+y4)//2), 15, (0, 0, 255), cv2.FILLED)
            handle_mouse_click("right")
            time.sleep(0.3)