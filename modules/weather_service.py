from datetime import datetime
from os import getenv
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen
import json

from dotenv import load_dotenv


load_dotenv()

WEATHERAPI_FORECAST_URL = "https://api.weatherapi.com/v1/forecast.json"
PLACEHOLDER_KEYS = {"", "your_weather_api_key_here", "your_weatherapi_key_here"}

DISTRICT_COORDINATES = {
    "Adilabad": (19.6641, 78.5320),
    "Bhadradri Kothagudem": (17.5546, 80.6197),
    "Hanamkonda": (18.0072, 79.5583),
    "Hyderabad": (17.3850, 78.4867),
    "Jagtial": (18.7949, 78.9166),
    "Jangaon": (17.7260, 79.1524),
    "Jayashankar Bhupalpally": (18.4369, 79.9866),
    "Jogulamba Gadwal": (16.2350, 77.7956),
    "Kamareddy": (18.3205, 78.3370),
    "Karimnagar": (18.4386, 79.1288),
    "Khammam": (17.2473, 80.1514),
    "Komaram Bheem Asifabad": (19.3650, 79.2740),
    "Mahabubabad": (17.6004, 80.0054),
    "Mahabubnagar": (16.7375, 77.9892),
    "Mancherial": (18.8756, 79.4591),
    "Medak": (18.0453, 78.2608),
    "Medchal-Malkajgiri": (17.6297, 78.4814),
    "Mulugu": (18.1910, 79.9435),
    "Nagarkurnool": (16.4821, 78.3247),
    "Nalgonda": (17.0575, 79.2684),
    "Narayanpet": (16.7488, 77.4954),
    "Nirmal": (19.0964, 78.3441),
    "Nizamabad": (18.6725, 78.0941),
    "Peddapalli": (18.6136, 79.3744),
    "Rajanna Sircilla": (18.3887, 78.8105),
    "Rangareddy": (17.3891, 78.0892),
    "Sangareddy": (17.6194, 78.0823),
    "Siddipet": (18.1018, 78.8526),
    "Suryapet": (17.1405, 79.6205),
    "Vikarabad": (17.3386, 77.9048),
    "Wanaparthy": (16.3623, 78.0622),
    "Warangal": (17.9689, 79.5941),
    "Yadadri Bhuvanagiri": (17.5151, 78.8856),
}


class WeatherServiceError(Exception):
    """Raised when weather data cannot be fetched or parsed."""


def get_supported_districts():
    return list(DISTRICT_COORDINATES.keys())


def _api_key():
    key = getenv("WEATHERAPI_KEY") or getenv("WEATHER_API_KEY") or ""
    key = key.strip()
    if key.lower() in PLACEHOLDER_KEYS:
        raise WeatherServiceError(
            "WeatherAPI.com key is missing. Add WEATHERAPI_KEY=your_real_key to the .env file."
        )
    return key


def _fetch_json(url, timeout=12):
    try:
        with urlopen(url, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        message = f"WeatherAPI.com returned HTTP {exc.code}."
        try:
            details = json.loads(exc.read().decode("utf-8"))
            message = details.get("error", {}).get("message", message)
        except (json.JSONDecodeError, UnicodeDecodeError):
            pass
        raise WeatherServiceError(message) from exc
    except URLError as exc:
        raise WeatherServiceError("Unable to reach WeatherAPI.com. Check internet connection.") from exc
    except TimeoutError as exc:
        raise WeatherServiceError("WeatherAPI.com request timed out.") from exc
    except json.JSONDecodeError as exc:
        raise WeatherServiceError("WeatherAPI.com returned invalid data.") from exc


def _build_forecast_url(latitude, longitude, forecast_days):
    query = urlencode(
        {
            "key": _api_key(),
            "q": f"{latitude},{longitude}",
            "days": max(1, min(int(forecast_days), 10)),
            "aqi": "no",
            "alerts": "yes",
        }
    )
    return f"{WEATHERAPI_FORECAST_URL}?{query}"


def _daily_forecast(data):
    rows = []
    for item in data.get("forecast", {}).get("forecastday", []):
        day = item.get("day", {})
        condition = day.get("condition", {})
        date_text = item.get("date", "")
        rows.append(
            {
                "date": date_text,
                "day": datetime.strptime(date_text, "%Y-%m-%d").strftime("%a") if date_text else "",
                "condition": condition.get("text", "Weather data unavailable"),
                "temp_max": round(day.get("maxtemp_c", 0), 1),
                "temp_min": round(day.get("mintemp_c", 0), 1),
                "rainfall_mm": round(day.get("totalprecip_mm", 0), 1),
                "rain_probability": day.get("daily_chance_of_rain", 0) or 0,
                "wind_speed": round(day.get("maxwind_kph", 0), 1),
            }
        )
    return rows


def build_farming_advisory(current, forecast):
    advisories = []
    next_day = forecast[0] if forecast else {}
    rain_probability = next_day.get("rain_probability", 0)
    rainfall_mm = next_day.get("rainfall_mm", 0)
    wind_speed = current.get("wind_speed", 0)
    temperature = current.get("temperature", 0)
    humidity = current.get("humidity", 0)
    condition = current.get("condition", "").lower()

    if rain_probability >= 70 or rainfall_mm >= 8:
        advisories.append("Postpone irrigation and fertilizer application because rain is likely.")
    elif rain_probability <= 25 and temperature >= 34:
        advisories.append("Plan light irrigation in the morning or evening to reduce heat stress.")
    else:
        advisories.append("Check soil moisture before irrigation; current weather looks manageable.")

    if wind_speed >= 25:
        advisories.append("Avoid pesticide or foliar nutrient spraying during windy hours.")
    elif humidity >= 80 and ("rain" in condition or "drizzle" in condition or "mist" in condition):
        advisories.append("Monitor crops for fungal disease and keep drainage channels clear.")
    else:
        advisories.append("Morning hours are suitable for spraying if local wind remains calm.")

    if temperature >= 38:
        advisories.append("Protect nursery beds and vegetables with shade or mulching where possible.")
    elif rainfall_mm > 20:
        advisories.append("Clear drainage channels to prevent waterlogging in low-lying fields.")
    else:
        advisories.append("Good window for field inspection, weeding, and crop monitoring.")

    return advisories


def get_weather_forecast(district="Warangal", forecast_days=5):
    if district not in DISTRICT_COORDINATES:
        raise WeatherServiceError(f"Weather location is not configured for {district}.")

    latitude, longitude = DISTRICT_COORDINATES[district]
    data = _fetch_json(_build_forecast_url(latitude, longitude, forecast_days))
    location = data.get("location", {})
    current_raw = data.get("current", {})
    condition = current_raw.get("condition", {})
    forecast = _daily_forecast(data)

    current = {
        "temperature": round(current_raw.get("temp_c", 0), 1),
        "feels_like": round(current_raw.get("feelslike_c", 0), 1),
        "humidity": current_raw.get("humidity", 0),
        "wind_speed": round(current_raw.get("wind_kph", 0), 1),
        "wind_gusts": round(current_raw.get("gust_kph", 0), 1),
        "precipitation": round(current_raw.get("precip_mm", 0), 1),
        "condition": condition.get("text", "Weather data unavailable"),
        "observed_at": current_raw.get("last_updated"),
    }

    return {
        "district": district,
        "api_location": location.get("name", district),
        "region": location.get("region", ""),
        "country": location.get("country", ""),
        "latitude": latitude,
        "longitude": longitude,
        "timezone": location.get("tz_id", ""),
        "current": current,
        "forecast": forecast,
        "advisory": build_farming_advisory(current, forecast),
        "source": "WeatherAPI.com",
    }
