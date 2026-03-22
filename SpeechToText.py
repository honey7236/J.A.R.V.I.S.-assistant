import speech_recognition as sr
from mtranslate import translate

recognizer = sr.Recognizer()

recognizer.energy_threshold = 800
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.6
recognizer.non_speaking_duration = 0.4


def translate_hindi_to_english(text):
    try:
        return translate(text, "en").lower()
    except:
        return text.lower()


def listen():
    with sr.Microphone() as source:
        print("Listening...")

        try:
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)

            try:
                text_hi = recognizer.recognize_google(audio, language="hi-IN")
                text_en = recognizer.recognize_google(audio, language="en-US")

                text = text_hi if len(text_hi) > len(text_en) else text_en

            except:
                return None

            text = text.lower()

            if len(text.strip()) < 2:
                return None

            return translate_hindi_to_english(text)

        except:
            return None