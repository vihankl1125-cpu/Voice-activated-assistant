import speech_recognition as sr
import pyttsx3
from datetime import datetime
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()
def get_audio():
    command = input("Enter your command: ")
    print(f"YOU SAID: {command}")
    return command.lower()
def respond_to_command(command):
    if "hello" in command:
        speak("Hello! How can I assist you today?")
    elif "time" in command:
        now = datetime.now()
        now = datetime.now().strftime("%H:%M")
        speak(f"The current time is {now}.")
    elif "goodbye" in command:
        speak("Goodbye! Have a great day!")
        return False
    else:
        speak("Sorry, I didn't understand that command.")
    return True
def main():
    speak("Welcome to the voice assistant. How can I help you?")
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break
if __name__ == "__main__":
    main()