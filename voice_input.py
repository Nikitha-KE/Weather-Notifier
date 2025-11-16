import sounddevice as sd
import numpy as np
import scipy.io.wavfile
import speech_recognition as sr

def get_city_from_voice():
    fs = 44100  # Sample rate
    duration = 5  # seconds
    print("🎙️ Recording... Say a city name...")
    
    # Record from microphone
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    print("✅ Recording complete.")

    # Save recording to a WAV file
    scipy.io.wavfile.write("output.wav", fs, recording)

    # Use speech recognition to convert audio to text
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio_data = recognizer.record(source)
        try:
            city = recognizer.recognize_google(audio_data)
            print(f"✅ You said: {city}")
            return city
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"❌ Could not request results; {e}")
            return None
