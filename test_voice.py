from utils.voice import speak, listen, create_audio


print("================================")
print("   Study Buddy Voice Test")
print("================================")

# Test text-to-speech
print("\nTesting speaker...")

speak("Hello! Welcome to Study Buddy AI.")
speak("Voice system is working correctly.")

print("✅ Speaker test completed.")


# Test microphone
print("\nTesting microphone...")
print("Please say something after the beep.")

text = listen()

if text:
    print("You said:", text)

    speak("You said " + text)

else:
    print("❌ Could not understand your voice.")
    speak("Sorry, I could not understand you.")

print("\n================================")
print("   Voice Test Completed")
print("================================")