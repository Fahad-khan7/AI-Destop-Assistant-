import datetime
import os
import speech_recognition as sr
import win32com.client
import webbrowser
from openai import OpenAI
from config import apikey

# ------------------------------
# Initialize global objects
# ------------------------------
client = OpenAI(api_key=apikey)
speaker = win32com.client.Dispatch("SAPI.SpVoice")
speaker.Volume = 100
speaker.Rate = 0
chatstr = ""

# ------------------------------
# Speak function
# ------------------------------
def say(text: str):
    """Speak text using Windows voice."""
    print(f"Assistant: {text}")
    speaker.Speak(text)

# ------------------------------
# Voice input function
# ------------------------------
def takecommand() -> str:
    """Listen to user's voice and return recognized text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio, language="en-PK")
        print(f"User said: {query}")
    except sr.UnknownValueError:
        print("Sorry, I couldn’t understand that.")
        query = ""
    except sr.RequestError:
        print("Network error. Please check your internet connection.")
        query = ""
    return query.lower().strip()

# ------------------------------
# GPT chat function
# ------------------------------
def chat(text):
    """Keep a chat history and talk using GPT."""
    global chatstr

    chatstr += f"User: {text}\nUOT bot: "

    try:
        response = client.responses.create(
            model="gpt-4o-mini",
            input=chatstr
        )
        reply = response.output_text.strip()
        say(reply)
        chatstr += f"{reply}\n"
        return reply
    except Exception as e:
        say("Sorry, I ran into an error.")
        print("Error:", e)
        return ""

# ------------------------------
# GPT file-writing function
# ------------------------------
def ai(input):
    """Use GPT to process input and write result to a file."""
    try:
        response = client.responses.create(
            model="gpt-4o-mini",
            input=input
        )
        output_text = response.output_text.strip()

        text1 = f"OpenAI response for prompt: {input}\n" \
                f"{'*' * 40}\n\n{output_text}"

        if not os.path.exists("Openai"):
            os.mkdir("Openai")

        # Safe filename handling
        filename = "output.txt"
        if "brain" in input:
            name_part = "".join(input.split("brain")[1:]).strip()
            if name_part:
                filename = f"{name_part}.txt"

        with open(os.path.join("Openai", filename), "w", encoding="utf-8") as f:
            f.write(text1)

        print(output_text)
        say("Using my brain, I wrote the response.")

    except Exception as e:
        say("I couldn't complete that task due to an error.")
        print("Error:", e)

# ------------------------------
# Main logic loop
# ------------------------------
say("Hello! I am UOT bot. How can I help you today?")

while True:
    text = takecommand()
    if not text:
        continue

    if any(word in text for word in ["exit", "quit", "stop"]):
        say("Goodbye!")
        break

    elif "open youtube" in text:
        say("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in text:
        say("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open facebook" in text:
        say("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open wikipedia" in text:
        say("Opening Wikipedia")
        webbrowser.open("https://www.wikipedia.org")

    elif "open chatgpt" in text:
        say("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    elif "open music" in text:
        music_path = r"C:\Users\zk789\AppData\Roaming\Spotify\Spotify.exe"
        if os.path.exists(music_path):
            say("Playing music")
            os.startfile(music_path)
        else:
            say("Sorry, I couldn’t find Spotify.")

    elif "open voice" in text:
        voice_path = r"C:\Users\zk789\OneDrive\Documents\Sound recordings\fahad.m4a"
        if os.path.exists(voice_path):
            say("Playing your voice recording")
            os.startfile(voice_path)
        else:
            say("Sorry, I couldn’t find that voice file.")

    elif "what is the time" in text:
        hour = datetime.datetime.now().strftime("%H")
        minute = datetime.datetime.now().strftime("%M")
        say(f"Sir, the time is {hour} bajke {minute} minutes.")

    elif "using brain" in text:
        ai(text)

    elif "rest chat" in text:
        chatstr = ""

    else:
        chat(text)