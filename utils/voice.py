import pyttsx3
import speech_recognition as sr
import os
import tempfile


# =====================================================
# TEXT TO SPEECH
# =====================================================

def speak(text):
    """
    Speaks text directly through the computer.
    """

    if not text:
        return

    engine = pyttsx3.init()

    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1.0)

    engine.say(text)
    engine.runAndWait()

    engine.stop()


# =====================================================
# TEXT TO AUDIO FILE
# =====================================================

def create_audio(text):
    """
    Converts text to a WAV audio file.
    Returns the path of the audio file.
    """

    if not text:
        return None

    engine = pyttsx3.init()

    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1.0)

    # Temporary WAV file
    audio_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".wav"
    )

    audio_path = audio_file.name

    audio_file.close()

    # Save speech
    engine.save_to_file(
        text,
        audio_path
    )

    engine.runAndWait()

    engine.stop()

    return audio_path


# =====================================================
# SPEECH TO TEXT
# =====================================================

def listen():
    """
    Listens through the microphone and converts
    speech into text.
    """

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("🎤 Listening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

            print("🔄 Recognizing...")

            text = recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            print("You said:", text)

            return text.lower()

        except sr.WaitTimeoutError:

            print("❌ No speech detected.")

            return ""

        except sr.UnknownValueError:

            print("❌ Could not understand the audio.")

            return ""

        except sr.RequestError as e:

            print("❌ Speech recognition error:", e)

            return ""