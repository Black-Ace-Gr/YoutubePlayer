import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def initialize():
    pass

user_input = input("Enter something to speak...")
speak(user_input)