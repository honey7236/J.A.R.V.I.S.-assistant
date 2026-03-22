# import pyttsx3

# engine = pyttsx3.init()

# def speak(text):
#     # Force SAPI5 (Windows) or NSSpeechSynthesizer (macOS)
#     engine = pyttsx3.init('sapi5')
#     engine.say(text)
#     engine.runAndWait()
#     # Adding this can help "reset" the engine state on some systems
#     engine.stop() 

# speak("Hello Honey")
# speak("How are you today")






import asyncio
import edge_tts
import pygame
import io

VOICE = "en-GB-RyanNeural"

pygame.mixer.init()

async def _speak_async(text, rate):
    communicate = edge_tts.Communicate(
        text=text, 
        voice=VOICE,
        rate=rate   # 🔥 Speed control here
        )

    audio_stream = b""

    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_stream += chunk["data"]

    audio_file = io.BytesIO(audio_stream)

    pygame.mixer.music.load(audio_file)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        continue

def speak(text, rate="+25%"):
    asyncio.run(_speak_async(text, rate))


# # 🔥 Test
# speak("Hello Honey, now I am much faster.")