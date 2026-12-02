# this backend file will extract data from geocoding API and weather API to get the weather details of particular location, provide it to frontend

import requests

def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        url, params=params, timeout=15
    )
    response.raise_for_status()

    # response.raise_for_status() will raise an HTTPError if the response status code is not 200 (OK).
    # timeout=15 will set a timeout of 15 seconds for the request.

    data = response.json()

    if not data.get("results"):
        return None

    location = data["results"][0]

    return {
        "city": location["name"],
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "country": location.get("country", "")
    }


def get_weather_data(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,

        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "is_day",
            "precipitation",
            "rain",
            "cloud_cover",
            "pressure_msl",
            "wind_speed_10m",
            "wind_direction_10m"
        ],

        "daily": [
            "pressure_msl_mean",
            "dew_point_2m_mean",
            "relative_humidity_2m_mean",
            "cloud_cover_mean",
            "sunshine_duration",
            "wind_direction_10m_dominant",
            "wind_speed_10m_mean"
        ],

        "timezone": "auto",
        "forecast_days": 7
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    current = data["current"]

    # extracting current weather data

    current_weather = {
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "apparent_temperature": current["apparent_temperature"],
        "precipitation": current["precipitation"],
        "rain": current["rain"],
        "cloud": current["cloud_cover"],
        "pressure": current["pressure_msl"],
        "wind_speed": current["wind_speed_10m"],
        "wind_direction": current["wind_direction_10m"]
    }

    # extracting daily forecast data

    daily = data["daily"]
    forecast = []

    for i in range(len(daily["time"])):
        forecast.append({
            "date": daily["time"][i],
            "day": int(daily["time"][i][-2:]),
            "pressure": daily["pressure_msl_mean"][i],
            "dewpoint": daily["dew_point_2m_mean"][i],
            "humidity": daily["relative_humidity_2m_mean"][i],
            "cloud": daily["cloud_cover_mean"][i],
            "sunshine": round(daily["sunshine_duration"][i] / 3600, 2),
            "winddirection": daily["wind_direction_10m_dominant"][i],
            "windspeed": daily["wind_speed_10m_mean"][i]
        })

    return {
        "current_weather": current_weather,
        "daily_forecast": forecast
    }


if __name__ == "__main__":

    location = get_coordinates("Jaipur")

    if location:
        print("Location:", location)

        weather = get_weather_data(
            location["latitude"],
            location["longitude"]
        )

        print("\nCurrent Weather:")
        print(weather["current_weather"])

        print("\n7-Day Forecast:")

        for day in weather["daily_forecast"]:
            print(day)

    else:
        print("Location not found.")