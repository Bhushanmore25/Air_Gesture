# # src/main.py
# import time
# from core.camera import Camera
# from core.hand_tracker import HandTracker
# from core.pipeline import Pipeline
# from actions.os_actions import get_screen_size

# def main():
#     # Initialize components
#     camera = Camera()
#     tracker = HandTracker(max_hands=2, detection_conf=0.5, tracking_conf=0.5)
#     pipeline = Pipeline()
    
#     # CHANGE: Added from girish.py - get screen dimensions for mouse control
#     screen_w, screen_h = get_screen_size()
    
#     # CHANGE: Added from girish.py - FPS tracking
#     pTime = 0

#     while True:
#         frame = camera.get_frame()
#         if frame is None:
#             continue

#         # CHANGE: Added from girish.py - hand detection with results
#         results = tracker.process(frame)
        
#         # CHANGE: Added from girish.py - draw gesture control region
#         frame = camera.draw_gesture_region(frame, screen_w, screen_h)

#         if results and results.multi_hand_landmarks:
#             # CHANGE: Added from girish.py - get landmarks as list for processing
#             lm_list = tracker.get_landmarks_list(frame)

#             if len(lm_list) != 0:
#                 # Get index finger tip position (landmark 8)
#                 hand_x, hand_y = lm_list[8][1], lm_list[8][2]

#                 # Map to screen coordinates
#                 mapped_x, mapped_y, is_in_region = camera.map_hand_to_screen(
#                     hand_x, hand_y, screen_w, screen_h
#                 )

#                 # CHANGE: Added from girish.py - handle mouse movement
#                 pipeline.process_mouse_movement(
#                     lm_list, mapped_x, mapped_y, is_in_region, screen_w, screen_h
#                 )

#             # CHANGE: Added from girish.py - detect finger clicks when hand fully visible
#             if len(lm_list) == 21:
#                 fingers = tracker.get_fingers_up(lm_list)
#                 # Process click gestures
#                 pipeline.process_click_gesture(fingers)

#         # CHANGE: Added from girish.py - FPS counter
#         cTime = time.time()
#         fps = 1 / (cTime - pTime) if cTime != pTime else 0
#         pTime = cTime
        
#         frame = camera.add_fps_counter(frame, fps)

#         camera.show(frame)

#     camera.release()

# if __name__ == "__main__":
#     main()
# src/main.py
import time
from core.camera import Camera
from core.hand_tracker import HandTracker
from core.pipeline import Pipeline
from actions.os_actions import get_screen_size
from ui.virtual_keyboard import btn_list, draw_all_btn
from gestures.pinch import PinchGesture
keyboard=False
keyboard_toggle_time = 0
wCam, hCam = 1280, 720
frameReduction=230
def main():
    global keyboard
    global keyboard_toggle_time
    camera = Camera()
    tracker = HandTracker(max_hands=2, detection_conf=0.5, tracking_conf=0.5)
    pipeline = Pipeline()
    pinch = PinchGesture() 
    
    screen_w, screen_h = get_screen_size()
    pTime = 0

    while True:
        frame = camera.get_frame()
        if frame is None:
            continue

        results = tracker.process(frame)

        if not keyboard:
            if results and results.multi_hand_landmarks:
                landmarks = results.multi_hand_landmarks[0].landmark
                pipeline.process_landmarks(landmarks)


            frame = camera.draw_gesture_region(frame, screen_w, screen_h)

            if results and results.multi_hand_landmarks:
                lm_list = tracker.get_landmarks_list(frame)

                if len(lm_list) != 0:
                    hand_x, hand_y = lm_list[8][1], lm_list[8][2]
                    mapped_x, mapped_y, is_in_region = camera.map_hand_to_screen(hand_x, hand_y, screen_w, screen_h)
                    x1, y1 = lm_list[8][1], lm_list[8][2]   # index
                    x2, y2 = lm_list[12][1], lm_list[12][2] # middle

                    fingers = tracker.get_fingers_up(lm_list)
                    if fingers[1] == 1 and fingers[2] == 0 and fingers[4] == 0 and fingers[3]==0 and 0 < x1 < frameReduction and 0 < y1 < frameReduction:
                        if time.time() - keyboard_toggle_time > 1:
                            keyboard = not keyboard
                            keyboard_toggle_time = time.time()

                    pipeline.process_mouse_movement(frame,lm_list, mapped_x,mapped_y,is_in_region,screen_w,screen_h,tracker,keyboard)
        else: 
            frame=draw_all_btn(frame,btn_list)
            lm_list = tracker.get_landmarks_list(frame)
            if(len(lm_list) != 0):
                x1, y1 = lm_list[8][1], lm_list[8][2]   # index
                x2, y2 = lm_list[12][1], lm_list[12][2] # middle

                fingers = tracker.get_fingers_up(lm_list)
                if fingers[1] == 1 and fingers[2] == 0 and fingers[4] == 0 and fingers[3]==0 and wCam-frameReduction < x1 < wCam and hCam - frameReduction < y1 < hCam:
                    if time.time() - keyboard_toggle_time > 1:
                        keyboard = not keyboard
                        keyboard_toggle_time = time.time()
                pinch.process(lm_list,frame)
        cTime = time.time()
        fps = 1 / (cTime - pTime) if cTime != pTime else 0
        pTime = cTime
        frame = camera.add_fps_counter(frame, fps)

        camera.show(frame)

    camera.release()


if __name__ == "__main__":
    main()
