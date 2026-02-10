import speech_recognition as sr
import pyttsx3
from overlay import update_listening, update_speaking

engine = pyttsx3.init()
recognizer = sr.Recognizer()

# IMPORTANT tuning
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.6
recognizer.phrase_threshold = 0.3
recognizer.non_speaking_duration = 0.4


def speak(text):
    update_speaking(text)
    engine.say(text)
    engine.runAndWait()
    update_speaking("")


def listen():
    with sr.Microphone() as source:
        update_listening("listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=4
            )
        except sr.WaitTimeoutError:
            update_listening("no speech detected")
            return ""

    try:
        text = recognizer.recognize_google(audio).lower()
        update_listening(text)
        return text
    except sr.UnknownValueError:
        update_listening("could not understand")
        return ""
    except sr.RequestError:
        update_listening("speech service error")
        return ""
