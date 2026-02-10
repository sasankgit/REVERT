import cv2
import mediapipe as mp
import pyautogui
import math
import time

# ==============================
# Utility
# ==============================
def distance(p1, p2):
    return math.hypot(p1.x - p2.x, p1.y - p2.y)

# ==============================
# MediaPipe setup
# ==============================
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Screen size
screen_w, screen_h = pyautogui.size()

# Prevent mouse failsafe
pyautogui.FAILSAFE = False

# ==============================
# Gesture thresholds
# ==============================
SINGLE_CLICK_THRESHOLD = 0.04      # thumb + index
DOUBLE_CLICK_THRESHOLD = 0.04      # index + middle

CLICK_COOLDOWN = 0.8               # seconds
DOUBLE_CLICK_COOLDOWN = 1.2

last_click_time = 0
last_double_click_time = 0

# ==============================
# Main gesture function
# ==============================
def start_gesture_control():
    global last_click_time, last_double_click_time

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Webcam not accessible")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            hand = result.multi_hand_landmarks[0]

            # Landmarks
            thumb = hand.landmark[4]
            index_finger = hand.landmark[8]
            middle_finger = hand.landmark[12]

            # Camera coordinates
            cam_x = int(index_finger.x * w)
            cam_y = int(index_finger.y * h)

            # Screen coordinates
            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)

            # ==============================
            # Move cursor
            # ==============================
            pyautogui.moveTo(screen_x, screen_y, duration=0.05)

            # ==============================
            # Draw red square
            # ==============================
            cv2.rectangle(
                frame,
                (cam_x - 12, cam_y - 12),
                (cam_x + 12, cam_y + 12),
                (0, 0, 255),
                2
            )

            # ==============================
            # Scroll
            # ==============================
            if index_finger.y < 0.35:
                pyautogui.scroll(50)
            elif index_finger.y > 0.65:
                pyautogui.scroll(-50)

            now = time.time()

            # ==============================
            # SINGLE CLICK (thumb + index)
            # ==============================
            pinch_single = distance(thumb, index_finger)

            if pinch_single < SINGLE_CLICK_THRESHOLD:
                if now - last_click_time > CLICK_COOLDOWN:
                    pyautogui.click()
                    last_click_time = now

                    cv2.putText(
                        frame,
                        "CLICK",
                        (cam_x + 20, cam_y),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 0, 255),
                        2
                    )

            # ==============================
            # DOUBLE CLICK (index + middle)
            # ==============================
            pinch_double = distance(index_finger, middle_finger)

            if pinch_double < DOUBLE_CLICK_THRESHOLD:
                if now - last_double_click_time > DOUBLE_CLICK_COOLDOWN:
                    pyautogui.doubleClick()
                    last_double_click_time = now

                    cv2.putText(
                        frame,
                        "DOUBLE CLICK",
                        (cam_x + 20, cam_y + 30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (255, 0, 0),
                        2
                    )

        # ==============================
        # Display
        # ==============================
        cv2.imshow("Revert Air Touch", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
