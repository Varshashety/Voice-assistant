import os
import sys
import tempfile
import time
import speech_recognition as sr
import pyttsx3
from gtts import gTTS
from playsound import playsound

# --- Settings ---
USE_GTTS = False   # set True to enable gTTS for TTS (requires internet)
LANG = "en"        # language for gTTS/recognizer

# --- Init pyttsx3 (offline TTS) ---
engine = pyttsx3.init()
engine.setProperty('rate', 165)  # speaking rate
engine.setProperty('volume', 1.0)

def speak_pyttsx3(text):
    """Speak using pyttsx3 (offline)."""
    engine.say(text)
    engine.runAndWait()

def speak_gtts(text):
    """Speak using gTTS (online) by saving an mp3 and playing it."""
    try:
        tts = gTTS(text=text, lang=LANG)
        tmpfile = os.path.join(tempfile.gettempdir(), "voice_assistant_out.mp3")
        tts.save(tmpfile)
        playsound(tmpfile)
        try:
            os.remove(tmpfile)
        except Exception:
            pass
    except Exception as e:
        # fallback to pyttsx3 if gTTS fails
        print("gTTS failed:", e)
        speak_pyttsx3(text)

def speak(text):
    """Choose TTS engine (gTTS optionally or pyttsx3)."""
    if USE_GTTS:
        speak_gtts(text)
    else:
        speak_pyttsx3(text)

# --- Init recognizer and microphone ---
r = sr.Recognizer()

def list_microphones():
    print("Available microphone devices:")
    for i, name in enumerate(sr.Microphone.list_microphone_names()):
        print(f"  {i}: {name}")

def listen(timeout=5, phrase_time_limit=7):
    """Listen from the default microphone and return recognized text (or None)."""
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.7)
        print("Listening...")
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except sr.WaitTimeoutError:
            print("No speech detected (timeout).")
            return None

    # Recognize with Google Web Speech API (no API key needed)
    try:
        text = r.recognize_google(audio, language=LANG)
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return None
    except sr.RequestError as e:
        print("Could not request results; check your network.", e)
        return None

# --- Simple command handling ---
def handle_command(text):
    if text is None:
        return
    text = text.lower()

    if "hello" in text or "hi" in text:
        speak("Hello! How can I help you today?")
    elif "time" in text:
        speak("I don't have the system time access set in this demo, but you can add it easily.")
    elif "your name" in text or "who are you" in text:
        speak("I'm a simple Python voice assistant. You can customize my responses.")
    elif "exit" in text or "quit" in text or "stop" in text:
        speak("Goodbye!")
        raise SystemExit
    else:
        # fallback echo or simple reply
        speak(f"You said: {text}")

if __name__ == "__main__":
    try:
        print("Voice assistant starting. Press Ctrl+C to quit.")
        print("Debug: Starting microphone list...")
        sys.stdout.flush()  # Force output to display
        list_microphones()
        time.sleep(0.5)

        try:
            while True:
                print("\nReady to listen...")
                sys.stdout.flush()  # Force output to display
                txt = listen(timeout=6, phrase_time_limit=6)
                handle_command(txt)
                time.sleep(0.3)
        except KeyboardInterrupt:
            print("Exiting...")
        except SystemExit:
            print("Assistant exited by command.")
    except Exception as e:
        print(f"Error starting assistant: {str(e)}")
        import traceback
        traceback.print_exc()
