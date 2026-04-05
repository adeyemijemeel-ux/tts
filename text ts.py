import speech_recognition as sr
import pyttsx3
import sounddevice as sd
from scipy.io.wavfile import write
from deep_translator import GoogleTranslator
def speak(text):
    engine = pyttsx3.init()
    engine. setProperty('rate', 150)
    voices = engine.getProperty('voices')
    if voices:
        engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    fs = 16000
    seconds = 5
    print(" Speak now ... ")
    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1,
    dtype='int16')
    sd.wait()
    write("temp.wav", fs, recording)
    recognizer = sr.Recognizer()
    with sr.AudioFile("temp.wav") as source:
        audio = recognizer.record(source)
    try:
        print(" Recognizing ... ")
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"You said: {text}")
        return text
    except sr. UnknownValueError:
        print("X Could not understand audio")
    except sr.RequestError as e:
        print(f"X API Error: {e}")
    return

def translate_text(text, target_language):
    try:

        translated = GoogleTranslator(source='auto', target=target_language).translate(text)
        print(f"Translated: {translated}")
        return translated
    except Exception as e:
        print(f"X Translation Error: {e}")
        return ""
def display_language_options():
    print("\n@ Available languages:")
    print("1. Hindi (hi)")
    print("2. French (fr)")
    print("3. Spanish (es)")
    print("4. German (de)")
    print("5. Russian (ru)")
    print("6. Gujarati (gu)")
    print("7. Arabic (ar)")
    print("8. Punjabi (pa)")

    choice = input("Select language (1-8): ")

    languages = {
        "1": "hi",
        "2": "fr",
        "3": "es",
        "4": "de",
        "5": "ru",
        "6": "gu",
        "7": "ar",
        "8": "pa"
    }
    return languages.get(choice, "es")

def main():
    print("=" * 40)
    print(" SPEECH TRANSLATOR")
    print("=" * 40)
    target_language = display_language_options()
    original_text = speech_to_text()
    if original_text:
        translated_text = translate_text(original_text, target_language)
        if translated_text:
            speak(translated_text)
            print( "Spoken output complete")

if __name__ == "__main__":  
    main()