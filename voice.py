import speech_recognition as sr
import pyttsx3
from overlay import update_listening, update_speaking

engine = pyttsx3.init()
recognizer = sr.Recognizer()


def speak(text):
    update_speaking(text)
    engine.say(text)
    engine.runAndWait()
    update_speaking("")


def listen():
    with sr.Microphone() as source:
        update_listening("listening...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio).lower()
        update_listening(text)
        return text
    except:
        update_listening("could not understand")
        return ""
