import requests

API_KEY = "fcfbdcc3a394c0d6f294795e38f3f219"  # 🔒 Replace with your real OpenWeatherMap API key

def get_weather(city):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        print("Error fetching weather:", e)
        return None

