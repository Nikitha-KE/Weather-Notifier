import tkinter as tk
from voice_input import get_city_from_voice
from get_weather import get_weather
from outfit_advisor import suggest_outfit
import pyttsx3

# ✅ Initialize Text-to-Speech engine
engine = pyttsx3.init()

# ✅ Create the GUI window
root = tk.Tk()
root.title("Live Weather Notifier Using AI")
root.geometry("500x300")
root.config(bg="#e0f7fa")

label = tk.Label(root, text="🎤 Click the button and say a city name", font=("Helvetica", 14), bg="#e0f7fa")
label.pack(pady=20)

result_label = tk.Label(root, text="", font=("Helvetica", 12), bg="#e0f7fa")
result_label.pack(pady=10)

def start_process():
    try:
        city = get_city_from_voice()
        print(f"✅ City detected: {city}")

        if not city:
            result_label.config(text="❌ Couldn't recognize voice.", fg="red")
            return

        weather_data = get_weather(city)
        if weather_data:
            temp = weather_data['main']['temp']
            condition = weather_data['weather'][0]['description']
            outfit = suggest_outfit(temp, condition)

            speak_text = f"The weather in {city} is {temp} degrees Celsius with {condition}. {outfit}"

            # ✅ Update GUI
            result_label.config(
                text=f"🌤️ Weather in {city}: {temp}°C, {condition}\n👗 Outfit Advice: {outfit}",
                fg="black"
            )

            # ✅ Print to terminal
            print(speak_text)

            # ✅ Speak using TTS
            engine.say(speak_text)
            engine.runAndWait()
        else:
            result_label.config(text="❌ Couldn't fetch weather data.", fg="red")
            print("❌ Couldn't fetch weather data.")
    except Exception as e:
        result_label.config(text=f"Error: {str(e)}", fg="red")
        print(f"⚠️ Error occurred: {str(e)}")

button = tk.Button(root, text="🎙️ Speak", command=start_process, bg="#0288d1", fg="white", font=("Helvetica", 14))
button.pack(pady=20)

root.mainloop()