import speech_recognition as sr
from SpeechToText import listen
import webbrowser
import musiclibrary
import requests
from TextToSpeech import speak
import os
from Gemeni_Intigration import aiprocess
from Basic_Commands import processcomand

def processcomand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")

    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")

    elif c.lower().startswith("play"):
        song = c.lower().replace("play", "").strip()
        if song in musiclibrary.music:
            link = musiclibrary.music[song]
            webbrowser.open(link)
        else:
            speak("Song not found")

    elif "news" in c.lower():
        newsapi = "5ffb3eafe8f6dd3da8cd3bb041cd0557"
        url = f"https://gnews.io/api/v4/top-headlines?category=general&lang=en&apikey={newsapi}"

        response = requests.get(url)
        data = response.json()

        articles = data["articles"]

        # fetch only headlines
        headlines = [article["title"] for article in articles]

        for i, title in enumerate(headlines, 1):
            speak(f"{i}. {title}")

    else: 
        #let open ai handle the request
        output = aiprocess(c)
        speak(output)


if __name__ == "__main__":
    speak("Initializing Jarvis....")

    while True:
        print("Waiting for wake word...")

        word = listen()

        if word:
            print(f"Heard: {word}")

        if word and "jarvis" in word:
            speak("Yes Honey sir")

            command = listen()

            if command:
                print(f"Command: {command}")
                processcomand(command)
            else:
                speak("I didn't catch that, please repeat.")
