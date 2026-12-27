import requests
import pandas as pd
import sqlite3

def extract() -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    headers = {
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0"
        }
    params = {
        "latitude": 52.4064,   # Poznań (dla Warszawy: 52.2297)
        "longitude": 16.9252,  # Poznań (dla Warszawy: 21.0122)
        "hourly": "temperature_2m,precipitation,wind_speed_10m",
        "forecast_days": 3,
        "timezone": "Europe/Warsaw"
    }
    req = requests.get(url, headers=headers, params=params, timeout=10)
    req.raise_for_status()
    return req.json()

dane = extract()
print("Klucze", dane.keys())