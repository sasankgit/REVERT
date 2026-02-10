from voice import listen, speak
from router import route
from gestures import start_gesture_control
from website import run_website, open_site
from filesystem import open_images_folder
from gemini_bridge import gemini_find_best_image
from code_editor import change_background
from overlay import start_overlay

start_overlay()

while True:
    cmd = listen()
    action = route(cmd)

    if action == "START":
        speak("Start command confirmed. Voice commands are now active.")

    elif action == "GESTURE_ON":
        speak("Air touch activated.")
        start_gesture_control()

    elif action == "RUN_SITE":
        speak("Running your website.")
        run_website()

    elif action == "OPEN_IMAGES":
        speak("Opening images folder.")
        open_images_folder()

    elif action == "GEMINI_SEARCH":
        speak("Searching for the best image.")
        img = gemini_find_best_image()
        if img:
            speak(f"I recommend {img}")
        else:
            speak("I could not find a suitable image.")

    elif action == "CHANGE_BG":
        speak("Changing the background image.")
        # Ensure 'wave.svg' exists in your path
        change_background("src/App.css", "wave.svg")

    elif action == "OPEN_SITE":
        speak("Opening your website.")
        open_site()

    else:
        speak("Command not recognized.")