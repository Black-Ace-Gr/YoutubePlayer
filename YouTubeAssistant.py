import pywhatkit
import pyttsx3


def assist(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    pywhatkit.playonyt(text)

user_input = input("Research on...")
assist(user_input)