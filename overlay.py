import cv2
import numpy as np
import threading

# Shared subtitle state
subtitle_state = {
    "listening": "",
    "speaking": ""
}

_running = True


def update_listening(text):
    subtitle_state["listening"] = text


def update_speaking(text):
    subtitle_state["speaking"] = text


def stop_overlay():
    global _running
    _running = False


def overlay_loop():
    global _running

    width, height = 800, 120
    screen = np.zeros((height, width, 3), dtype=np.uint8)

    cv2.namedWindow("Revert Overlay", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Revert Overlay", width, height)

    # Try to keep it on top
    try:
        cv2.setWindowProperty(
            "Revert Overlay",
            cv2.WND_PROP_TOPMOST,
            1
        )
    except:
        pass

    while _running:
        screen[:] = (15, 15, 15)

        listening = subtitle_state["listening"]
        speaking = subtitle_state["speaking"]

        cv2.putText(
            screen,
            f"🎙 Listening: {listening}",
            (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        cv2.putText(
            screen,
            f"🗣 Revert: {speaking}",
            (10, 85),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 200, 0),
            2
        )

        cv2.imshow("Revert Overlay", screen)

        if cv2.waitKey(50) & 0xFF == 27:
            break

    cv2.destroyAllWindows()


def start_overlay():
    t = threading.Thread(target=overlay_loop, daemon=True)
    t.start()
