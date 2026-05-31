import os
import requests

# Fallback mechanism to look for your API key in environment variables if hardcoding is skipped
API_KEY = os.getenv("OPENWEATHER_API_KEY", "YOUR_API_KEY")

def get_weather(city):
    """
    Fetches real-time weather data for a given city/district from the OpenWeatherMap API.
    Handles typos, network drops, and missing API keys gracefully.
    """
    # 1. Protection guardrails for missing configurations or inputs
    if not city or not str(city).strip():
        return "Please specify a valid district or city name."
        
    if API_KEY == "YOUR_API_KEY" or not API_KEY:
        return "Weather service is not configured yet. Set your OpenWeather API key to access live weather details."

    # Strip whitespace and format query strings for URLs safely
    clean_city = str(city).strip()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={clean_city}&appid={API_KEY}&units=metric"

    try:
        # Set a 5-second timeout so the website doesn't hang forever if OpenWeather servers are slow
        response = requests.get(url, timeout=5)
        
        # Catch explicit HTTP errors (like 401 Unauthorized or 404 Not Found)
        if response.status_code == 404:
            return f"Could not find weather data for region: '{clean_city}'. Please check the spelling."
        elif response.status_code == 401:
            return "Weather service authentication failed. Invalid API Key."
            
        data = response.json()

        # 2. Extract elements safely using dictionary getters to prevent KeyErrors
        temp = data.get("main", {}).get("temp", "N/A")
        humidity = data.get("main", {}).get("humidity", "N/A")
        
        weather_list = data.get("weather", [{}])
        description = weather_list[0].get("description", "clear sky") if weather_list else "clear sky"

        return f"Current weather in {clean_city.capitalize()}:\n• Temperature: {temp}°C\n• Humidity: {humidity}%\n• Condition: {description.capitalize()}."

    except requests.exceptions.RequestException:
        return "Weather information currently unavailable due to network connectivity issues."
    except Exception as e:
        print(f"⚠️ Internal error in weather module: {e}")
        return "Unable to fetch real-time weather information at this time."
