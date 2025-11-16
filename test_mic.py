
import speech_recognition as sr
import sounddevice as sd
import numpy as np
import io

recognizer = sr.Recognizer()

def record_audio(duration=3, samplerate=44100):
    print("🎤 Recording... Say something!")
    audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()
    return audio_data.flatten(), samplerate

def main():
    try:
        audio_np, samplerate = record_audio()
        audio_bytes = audio_np.tobytes()
        audio = sr.AudioData(audio_bytes, samplerate, 2)
        
        print("🎧 Recognizing...")
        text = recognizer.recognize_google(audio)
        print("✅ You said:", text)
        
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    main()