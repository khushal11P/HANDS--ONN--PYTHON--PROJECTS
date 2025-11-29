import matplotlib.pyplot as plt
import pyttsx3
import speech_recognition as sr
import webbrowser
import os
import pywhatkit

speaker = pyttsx3.init()
mic = sr.Recognizer()

speaker.say("Welcome to AI")
speaker.runAndWait()
with sr.Microphone() as source:
    print("Start Speaking.....")
    voice = mic.listen(source)

try:
    text = mic.recognize_google(voice)
    text = text.lower()
    print("You said: ", text)
except sr.UnknownValueError:
    print("Could not understand audio")
    text = ""
except sr.RequestError:
    print("Internet error")
    text = ""

if "open notepad" in text:
    print("Opening notepad.....")
    os.system("notepad")

elif "send message" in text:
    print("Sending MSG....")
    pywhatkit.sendwhatmsg_instantly("+918597100716", "Hi")
