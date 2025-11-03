import requests
import os

def get_weather_prediction(location):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise ValueError("Missing OpenWeather API key")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        raise ValueError("Could not fetch weather data")

    data = response.json()
    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]

    return f"{weather.capitalize()} with a temperature of {temp}°C"
