# src/core/pipeline.py
import time
from engine.gesture_engine import GestureEngine
from actions.action_mapper import handle_action, handle_mouse_move, handle_mouse_click
import autopy
from gestures.mouse import ClickGesture

wCam, hCam = 1280, 720
frameReduction=230

class Pipeline:
    def __init__(self):
        self.engine = GestureEngine()
        # CHANGE: Added from girish.py for mouse control smoothing and click timing
        self.smooth_factor = 7  # Smoothing factor for mouse movement
        self.prev_x = 0
        self.prev_y = 0
        self.click_delay = 1.0  # Minimum seconds between clicks
        self.last_click_time = 0

    def process_landmarks(self, landmarks):
    
        gesture = self.engine.process(landmarks)
        if gesture:
           handle_action(gesture)


    # CHANGE: Added from girish.py - process mouse movement from hand position
    def process_mouse_movement(self,frame,lm_list, hand_x, hand_y, is_in_region, screen_w, screen_h,tracker,keyboard):
        """
        Handle mouse movement with smoothing.
        lm_list: landmark list [id, x, y]
        hand_x, hand_y: position of hand (index finger tip)
        is_in_region: whether hand is within active control region
        """
        wScr, hScr = autopy.screen.size()
        if len(lm_list) != 0 and is_in_region:

            fingers = tracker.get_fingers_up(lm_list)
            ClickGesture(fingers,lm_list,frame,wScr,hScr)
        # elif len(lm_list) != 0:
            
        #     x1, y1 = lm_list[8][1], lm_list[8][2]  
        #     x2, y2 = lm_list[12][1], lm_list[12][2]
        #     fingers = tracker.get_fingers_up(lm_list)
        #     if fingers[1] == 1 and fingers[2] == 0 and fingers[4] == 0 and fingers[3]==0 and 0< x1 <hCam-frameReduction and 0< x2 <hCam-frameReduction and frameReduction < y1 <hCam and frameReduction < y2 <hCam:
        #         keyboard=True
            # handle_mouse_move(curr_x, curr_y)
            

    # CHANGE: Added from girish.py - process click gestures based on finger positions
    # def process_click_gesture(self, fingers):
        """
        Detect click gestures from finger positions.
        fingers: list of 4 values (0/1) for index, middle, ring, pinky - if they're up
        
        LEFT CLICK: index + middle fingers up
        RIGHT CLICK: index + pinky fingers up
        """
        # current_time = time.time()

        # # LEFT CLICK: index + middle up, ring + pinky down
        # if (fingers[0] == 1 and fingers[1] == 1 and
        #     fingers[2] == 0 and fingers[3] == 0):

        #     if current_time - self.last_click_time > self.click_delay:
        #         handle_mouse_click('left')
        #         self.last_click_time = current_time

        # # RIGHT CLICK: index + pinky up, middle + ring down
        # elif (fingers[0] == 1 and fingers[3] == 1 and
        #       fingers[1] == 0 and fingers[2] == 0):

        #     if current_time - self.last_click_time > self.click_delay:
        #         handle_mouse_click('right')
        #         self.last_click_time = current_time
