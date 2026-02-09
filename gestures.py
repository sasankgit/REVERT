import cv2
import mediapipe as mp
import pyautogui
import numpy as np

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
screen_w, screen_h = pyautogui.size()

def start_gesture_control():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            hand = result.multi_hand_landmarks[0]
            index_finger = hand.landmark[8]

            x = int(index_finger.x * w)
            y = int(index_finger.y * h)

            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)

            # MOVE CURSOR
            pyautogui.moveTo(screen_x, screen_y)

            # DRAW RED SQUARE
            cv2.rectangle(frame, (x-10,y-10), (x+10,y+10), (0,0,255), 2)

            # SCROLL
            if index_finger.y < 0.4:
                pyautogui.scroll(40)
            elif index_finger.y > 0.6:
                pyautogui.scroll(-40)

        cv2.imshow("Revert Air Touch", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
