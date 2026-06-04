import requests


class OpenMeteoArchiveService:

    BASE_URL = "https://archive-api.open-meteo.com/v1/archive"

    @staticmethod
    def fetch_historical_weather(
        latitude: float,
        longitude: float,
        start_date: str,
        end_date: str
    ):
        response = requests.get(
            OpenMeteoArchiveService.BASE_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "start_date": start_date,
                "end_date": end_date,
                "daily": [
                    "temperature_2m_mean",
                    "rain_sum",
                    "wind_speed_10m_max"
                ],
                "timezone": "auto"
            },
            timeout=60
        )

        response.raise_for_status()

        return response.json()
    