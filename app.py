import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"
CACHE_SECONDS = 600
_cache = {}

def get_json(url, params):
    """Fetch JSON from OpenWeather, with a short in-memory cache."""
    cache_key = (url, tuple(sorted(params.items())))
    now = time.time()

    if cache_key in _cache:
        saved_at, data = _cache[cache_key]
        if now - saved_at < CACHE_SECONDS:
            return data

    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 401:
        raise RuntimeError("API key is invalid or not active yet. Check your key and try again later.")
    if response.status_code == 404:
        raise RuntimeError("City not found. Check the spelling and try again.")
    response.raise_for_status()

    data = response.json()
    _cache[cache_key] = (now, data)
    return data

def get_weather(city):
    if not API_KEY:
        raise RuntimeError("API key missing. Add OPENWEATHER_API_KEY to your .env file.")

    common = {"q": city, "appid": API_KEY, "units": "metric"}
    current = get_json(f"{BASE_URL}/weather", common)
    forecast = get_json(f"{BASE_URL}/forecast", common)
    return current, forecast

def display_weather(current, forecast):
    city = current.get("name", "Unknown")
    country = current.get("sys", {}).get("country", "")
    main = current.get("main", {})
    weather = current.get("weather", [{}])[0]

    print("\n" + "=" * 42)
    print(f" WEATHER FOR {city}, {country}")
    print("=" * 42)
    print(f"Temperature : {main.get('temp', 'N/A')} °C")
    print(f"Feels like  : {main.get('feels_like', 'N/A')} °C")
    print(f"Humidity    : {main.get('humidity', 'N/A')}%")
    print(f"Conditions  : {weather.get('description', 'N/A').title()}")

    print("\nSHORT FORECAST")
    print("-" * 42)
    # OpenWeather 5-day forecast provides readings in 3-hour intervals.
    # Display one forecast entry per day (around midday where available).
    entries = forecast.get("list", [])
    shown_days = set()
    for item in entries:
        date_text = item.get("dt_txt", "")
        day = date_text[:10]
        hour = date_text[11:13]
        if day and day not in shown_days and hour in ("12", "15", "18"):
            details = item.get("main", {})
            description = item.get("weather", [{}])[0].get("description", "N/A")
            print(f"{day}: {details.get('temp', 'N/A')} °C, {description.title()}")
            shown_days.add(day)
            if len(shown_days) == 3:
                break

    if not shown_days:
        print("Forecast information is currently unavailable.")
    print("=" * 42 + "\n")

def main():
    print("Welcome to the Live Weather App")
    print("Enter 'q' to quit.")

    while True:
        city = input("\nEnter city name: ").strip()
        if city.lower() in ("q", "quit", "exit"):
            print("Thank you for using the Weather App!")
            break
        if not city:
            print("Please enter a city name.")
            continue

        try:
            current, forecast = get_weather(city)
            display_weather(current, forecast)
        except requests.exceptions.Timeout:
            print("Request timed out. Check your internet connection and try again.")
        except requests.exceptions.ConnectionError:
            print("Could not connect to the weather service. Check your internet connection.")
        except requests.exceptions.HTTPError as error:
            print(f"Weather service returned an HTTP error: {error}")
        except (requests.exceptions.RequestException, RuntimeError) as error:
            print(f"Error: {error}")
        except (KeyError, IndexError, TypeError, ValueError):
            print("The weather service returned an unexpected response. Please try again.")

if __name__ == "__main__":
    main()
