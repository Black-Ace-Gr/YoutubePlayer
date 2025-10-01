import speech_recognition as sr
import pyttsx3
import pywhatkit

listener = sr.Recognizer()
engine = pyttsx3.init()

engine.say("What should I play on YouTube?")
engine.runAndWait()

with sr.Microphone() as source:
    print("Listening...")
    voice = listener.listen(source)
    command = listener.recognize_google(voice)
    print("You said:", command)

    engine.say(f"Playing {command} on YouTube")
    engine.runAndWait()
    pywhatkit.playonyt(command)
