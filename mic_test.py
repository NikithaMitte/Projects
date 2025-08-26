import speech_recognition as sr
import pyttsx3
import datetime
import pyjokes

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone(device_index=1) as source:   # try Mic 1 first, change if needed
        print("🎤 Listening... Speak now!")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)  # NO timeout
    
    try:
        command = recognizer.recognize_google(audio, language="en-IN")
        print("✅ Google heard:", command)   # debug print
        return command.lower()
    except sr.UnknownValueError:
        speak("❌ Could not understand audio")
        return ""
    except sr.RequestError as e:
        speak(f"⚠️ Network error: {e}")
        return ""

def run_assistant():
    command = listen()

    if "time" in command:
        speak("The time is " + datetime.datetime.now().strftime("%I:%M %p"))

    elif "date" in command:
        speak("Today's date is " + datetime.datetime.now().strftime("%d %B %Y"))

    elif "joke" in command:
        speak(pyjokes.get_joke())

    elif "hello" in command:
        speak("Hello! Nice to meet you.")

    elif "your name" in command:
        speak("I am your simple voice assistant.")

    elif "bye" in command or "stop" in command:
        speak("Goodbye! See you soon.")
        exit()

    else:
        speak("Sorry, I don't have a response for that yet.")

while True:
    run_assistant()
