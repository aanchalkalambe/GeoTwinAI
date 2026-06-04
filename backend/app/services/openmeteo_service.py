import requests


class OpenMeteoService:

    BASE_URL = "https://api.open-meteo.com/v1/forecast"

    @staticmethod
    def fetch_current_weather(
        latitude: float,
        longitude: float
    ):
        response = requests.get(
            OpenMeteoService.BASE_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": [
                    "temperature_2m",
                    "relative_humidity_2m",
                    "wind_speed_10m"
                ]
            },
            timeout=30
        )

        response.raise_for_status()

        return response.json()