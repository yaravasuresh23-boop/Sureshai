import speech_recognition as sr
import pyttsx3

# Initialize text-to-speech
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen to the microphone and return the recognized text."""
    recognizer = sr.Recognizer()

    # Recognition settings
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 0.8

    try:
        with sr.Microphone() as source:
            print("=" * 50)
            print("🎤 Microphone opened successfully.")
            print("🔇 Adjusting for background noise...")
            recognizer.adjust_for_ambient_noise(source, duration=2)

            print("🎤 Listening... Please speak now.")
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        print("✅ Audio captured.")
        print("🔍 Recognizing speech...")

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        print(f"✅ You said: {text}")

        text = text.lower()

        # Wake word check
        if "hey suresh" in text:
            command = text.replace("hey suresh", "", 1).strip()
            print(f"✅ Wake word detected.")
            print(f"📌 Command: {command}")
            return command

        print("⚠ Wake word 'Hey Suresh' not detected.")
        return ""

    except sr.WaitTimeoutError:
        print("❌ ERROR: No speech detected within 5 seconds.")
        return ""

    except sr.UnknownValueError:
        print("❌ ERROR: Speech was heard, but Google could not understand it.")
        print("Possible reasons:")
        print("- Speak louder.")
        print("- Reduce background noise.")
        print("- Check microphone volume.")
        return ""

    except sr.RequestError as e:
        print("❌ ERROR: Could not connect to Google Speech Recognition.")
        print("Reason:", e)
        print("Check your internet connection.")
        return ""

    except OSError as e:
        print("❌ ERROR: Microphone not found or unavailable.")
        print("Reason:", e)

        print("\nAvailable microphones:")
        try:
            for i, name in enumerate(sr.Microphone.list_microphone_names()):
                print(f"{i}: {name}")
        except:
            print("No microphones detected.")

        return ""

    except Exception as e:
        print("❌ UNEXPECTED ERROR")
        print("Type :", type(e).__name__)
        print("Message :", str(e))
        return ""


# Test the program
if __name__ == "__main__":
    print("Voice Assistant Started")
    print()

    while True:
        command = listen()

        if command:
            speak(f"You said {command}")