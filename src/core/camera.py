# src/core/camera.py
import cv2
import numpy as np
wCam, hCam = 1280, 720
frameReduction=230
class Camera:
    def __init__(self, width=1280, height=720):
        self.cap = None

        # Try multiple camera indices safely
        for index in range(5):
            # cap = cv2.VideoCapture(index, cv2.CAP_V4L2)   # for rohit external camera
            cap = cv2.VideoCapture(0)         # for integrated camera
            cap.set(3, wCam)
            cap.set(4, hCam)
            if cap.isOpened():
                self.cap = cap
                break
            cap.release()

        if self.cap is None:
            raise RuntimeError("❌ Cannot open camera")

        # Request resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        # Read actual resolution
        self.frame_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.frame_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        print(f"📷 Camera initialized at {self.frame_width}x{self.frame_height}")

    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame

    # Map hand to screen coordinates
    def map_hand_to_screen(self, hand_x, hand_y, screen_w, screen_h):
        rect_w = int(screen_w * 0.75)
        rect_h = int(screen_h * 0.75)
        rect_x1 = int((screen_w - rect_w) / 2)
        rect_y1 = int((screen_h - rect_h) / 2)

        scale_x = self.frame_width / screen_w
        scale_y = self.frame_height / screen_h

        ix1 = int(rect_x1 * scale_x)
        iy1 = int(rect_y1 * scale_y)
        ix2 = int((rect_x1 + rect_w) * scale_x)
        iy2 = int((rect_y1 + rect_h) * scale_y)

        if ix1 <= hand_x <= ix2 and iy1 <= hand_y <= iy2:
            mapped_x = np.interp(hand_x, (ix1, ix2), (0, screen_w))
            mapped_y = np.interp(hand_y, (iy1, iy2), (0, screen_h))
            return mapped_x, mapped_y, True

        return hand_x, hand_y, False

    # Draw gesture region
    def draw_gesture_region(self, frame, screen_w, screen_h):
        cv2.rectangle(frame,(frameReduction,frameReduction),(wCam-frameReduction,hCam-frameReduction),(255,0,255),2)
        cv2.rectangle(frame, (0,0), (frameReduction,frameReduction), (0, 255, 0), 3)
        return frame

    def show(self, frame, window_name="Air Gesture OS"):
        # Create window only once
        if not hasattr(self, "_window_created"):
            cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

            # Force correct size
            cv2.resizeWindow(
                window_name,
                self.frame_width,
                self.frame_height
            )

            # Force window to appear on screen
            cv2.moveWindow(window_name, 100, 100)

            self._window_created = True
            self._topmost_set = False

        cv2.imshow(window_name, frame)

        # Set ALWAYS ON TOP after window is visible (very important)
        if not self._topmost_set:
            cv2.setWindowProperty(
                window_name,
                cv2.WND_PROP_TOPMOST,
                1
            )
            self._topmost_set = True

        # Exit safely
        if cv2.waitKey(1) & 0xFF == ord('q'):
            self.release()
            exit()

    def add_fps_counter(self, frame, fps):
        cv2.putText(
            frame,
            f'FPS: {int(fps)}',
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (255, 0, 255),
            2
        )
        return frame

    def release(self):
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
