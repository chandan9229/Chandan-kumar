import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import pywhatkit
import os
import sys
import google.generativeai as genai

# ================== GEMINI CONFIG ===============

from google import genai

# 🔐 NEW API KEY here (old wali delete kar dena)
client = genai.Client(api_key="AIzaSyDPeTkKGpDgqhYM_yKWGp8URY2Tha3J8-Q")

def ask_gemini(question):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=question
        )
        return response.text   # ✅ TEXT return karo, audio nahi
    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I am not able to answer right now."

# ================== VOICE ENGINE ==================
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ================== WISH ME ==================
def wishMe():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning")
    elif hour < 18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")
    speak("I am Jarvis. How can I help you")

# ================== TAKE COMMAND ==================
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("You said:", query)
        return query.lower()
    except sr.UnknownValueError:
        speak("I did not understand. Please say again")
        return ""
    except sr.RequestError:
        speak("Internet problem")
        return ""

# ================== MAIN PROGRAM ==================
if __name__ == "__main__":
    wishMe()

    while True:
        query = takeCommand()

        if query == "":
            continue

        # -------- BASIC COMMANDS --------
        if 'time' in query:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")

        elif 'date' in query:
            date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {date}")

        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif 'open notepad' in query:
            speak("Opening Notepad")
            os.system("notepad")

        elif 'open calculator' in query:
            speak("Opening Calculator")
            os.system("calc")

        elif query.startswith('play'):
            song = query.replace('play', '').strip()
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

        # -------- WIKIPEDIA --------
        elif 'wikipedia' in query:
            speak("Searching Wikipedia")
            try:
                topic = query.replace("wikipedia", "")
                result = wikipedia.summary(topic, sentences=2)
                speak(result)
            except:
                speak("No result found on Wikipedia")

        # -------- EXIT --------
        elif 'exit' in query or 'bye' in query or 'stop' in query:
            speak("Goodbye. Have a nice day")
            sys.exit()

        # -------- GEMINI AI (DEFAULT) --------
        else:
            speak("Let me think")
            answer = ask_gemini(query)
            print("Gemini:", answer)
            speak(answer)
