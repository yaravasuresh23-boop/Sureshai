import requests


def get_coordinates(city):
    """
    Get latitude and longitude for a city.
    """
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        if "results" not in data:
            return None

        place = data["results"][0]

        return place["latitude"], place["longitude"]

    except:
        return None


def get_weather(city):
    """
    Returns formatted weather information.
    """

    coords = get_coordinates(city)

    if coords is None:
        return "City not found!"

    latitude, longitude = coords

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m",
            "weather_code"
        ]
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        current = data["current"]

        weather = f"""
City : {city.title()}

Temperature : {current['temperature_2m']} °C

Feels Like : {current['apparent_temperature']} °C

Humidity : {current['relative_humidity_2m']} %

Wind Speed : {current['wind_speed_10m']} km/h

Weather Code : {current['weather_code']}
"""

        return weather

    except:
        return "Unable to fetch weather."