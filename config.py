import os
# config.py
DB_CONFIG = {
    'user': 'root',
    'password': '',
    'host': 'localhost',
    'database': 'AirQualityDB',
    'raise_on_warnings': True
}

API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")
BASE_URL = "http://api.openweathermap.org/data/2.5/air_pollution"
