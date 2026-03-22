import speech_recognition as sr

def test_microphone():
    print("========== V-NAS HARDWARE DIAGNOSTIC ==========")
    r = sr.Recognizer()
    
    print("\n[1] Detecting attached audio devices...")
    try:
        mics = sr.Microphone.list_microphone_names()
        for index, name in enumerate(mics):
            print(f"   Device {index}: {name}")
    except Exception as e:
        print(f"   ❌ FAILED to list devices: {e}")

    print("\n[2] Initializing Windows Default Microphone...")
    try:
        with sr.Microphone() as source:
            print("   ✅ Microphone accessed successfully.")
            print("   -> Calibrating for background noise (1 second)...")
            r.adjust_for_ambient_noise(source, duration=1)
            
            print("\n   🎙️ SPEAK NOW! (Say something like 'Testing 1 2 3')")
            # We are using a generous 10-second timeout here
            audio = r.listen(source, timeout=10, phrase_time_limit=10)
            
            print("   -> Audio captured! Sending to Google for translation...")
            text = r.recognize_google(audio)
            print(f"\n   ✅ SUCCESS! The system heard: '{text}'")
            
    except sr.WaitTimeoutError:
        print("\n   ❌ ERROR: Listening timed out. The mic turned on, but captured absolute silence.")
        print("   -> FIX: Check Windows Privacy settings or check if your physical mic is muted.")
    except sr.UnknownValueError:
        print("\n   ❌ ERROR: Audio was captured, but it was too muffled to understand.")
    except Exception as e:
        print(f"\n   ❌ CRITICAL ERROR: {str(e)}")

if __name__ == "__main__":
    test_microphone()