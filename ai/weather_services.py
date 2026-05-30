import requests

API_KEY = "YOUR_API_KEY"

def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        data = requests.get(url).json()

        return f"""
Temperature: {data['main']['temp']}°C
Humidity: {data['main']['humidity']}%
Condition: {data['weather'][0]['description']}
"""
    except:
        return "Weather information unavailable."