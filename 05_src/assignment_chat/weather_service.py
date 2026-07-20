import requests

#weather function based on lat and long
def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "precipitation",
            "wind_speed_10m"
        ]
    }

    response = requests.get(url, params=params)

    data = response.json()

    return data["current"]