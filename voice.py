import speech_recognition as sr
import pyttsx3
import threading

engine = pyttsx3.init()
recognizer = sr.Recognizer()

# Slightly better voice detection configs
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True

def speak(text, update_ui_cb=None):
    if update_ui_cb:
        update_ui_cb(text, is_user=False)
    
    def run_speech():
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print("Speech error:", e)
            
    t = threading.Thread(target=run_speech, daemon=True)
    t.start()
    return t

def listen(update_ui_cb=None):
    with sr.Microphone() as source:
        if update_ui_cb:
            update_ui_cb("Listening...", is_status=True)
        # Improve voice detection with ambient noise adjustment
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            if update_ui_cb:
                update_ui_cb("Timeout", is_status=True)
            return ""

    try:
        if update_ui_cb:
            update_ui_cb("Processing...", is_status=True)
        text = recognizer.recognize_google(audio).lower()
        if update_ui_cb:
            update_ui_cb(text, is_user=True)
        return text
    except sr.UnknownValueError:
        if update_ui_cb:
            update_ui_cb("Could not understand", is_status=True)
        return ""
    except sr.RequestError as e:
        if update_ui_cb:
            update_ui_cb(f"API Error: {e}", is_status=True)
        return ""
