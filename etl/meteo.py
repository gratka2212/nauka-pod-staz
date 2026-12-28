import requests
import pandas as pd
import sqlite3

def extract(miasto: str, lat: float, long: float) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    headers = {
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0"
        }
    params = {
        "latitude": lat,   # Poznań (dla Warszawy: 52.2297)
        "longitude": long,  # Poznań (dla Warszawy: 21.0122)
        "hourly": "temperature_2m,precipitation,wind_speed_10m",
        "forecast_days": 3,
        "timezone": "Europe/Warsaw"
    }
    req = requests.get(url, headers=headers, params=params, timeout=10)
    req.raise_for_status()
    dane = req.json()
    dane["miasto"] = miasto
    return dane

def transform(stare_dane) -> pd.DataFrame:
    df = pd.DataFrame(stare_dane['hourly'])
    df = df.rename(columns={"time":"czas","temperature_2m":"temperatura_c","precipitation":"opady_mm","wind_speed_10m":"wiatr_kmh"})
    df["czas"] = pd.to_datetime(df["czas"])
    df["odczuwalny_chlod_wiatr"] = round(df["temperatura_c"] - 0.1*df["wiatr_kmh"], 2)
    df["miasto"] = stare_dane["miasto"]
    df = df[["miasto","czas","temperatura_c","opady_mm","wiatr_kmh","odczuwalny_chlod_wiatr"]]
    return df

def load(df: pd.DataFrame, sciezka_db: str = "prognoza_pogody.db"):
    df["czas"] = df["czas"].dt.strftime("%Y-%m-%d %H:%M")
    with sqlite3.connect(sciezka_db) as conn:
        try:
            stare_dane = pd.read_sql_query("SELECT * FROM prognoza", conn)
            polaczone_dane = pd.concat([stare_dane, df], ignore_index=True)
            polaczone_dane = polaczone_dane.drop_duplicates(subset=["miasto", "czas"], keep="last")
        except pd.errors.DatabaseError:
            polaczone_dane = df.copy()

        polaczone_dane = polaczone_dane.sort_values(["miasto","czas"])
        polaczone_dane.to_sql("prognoza", conn, if_exists="replace", index=False)


if __name__ == "__main__":
    miasta = [["Poznań", 52.4064, 16.9252],["Warszawa", 52.2297, 21.0122]]
    for miasto in miasta:
        dane = extract(miasto[0], miasto[1], miasto[2])
        df = transform(dane)
        load(df)

    conn = sqlite3.connect("prognoza_pogody.db")
    q = """
    SELECT * FROM prognoza
    """
    print(pd.read_sql_query(q, conn))