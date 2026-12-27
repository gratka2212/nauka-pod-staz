import requests
import pandas as pd
import sqlite3

def extract_kursy(waluta: str, dni: int = 60) -> dict:
    baza = "https://api." + "nbp.pl/api/exchangerates/rates/a"
    url = f"{baza}/{waluta.lower()}/last/{dni}/?format=json"
    headers = {
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

    odpowiedz = requests.get(url, headers=headers, timeout=10)
    odpowiedz.raise_for_status()
    return odpowiedz.json()

def transform_kursy(surowe_dane: dict) -> pd.DataFrame:
    df = pd.DataFrame(surowe_dane['rates'])
    df['waluta'] = surowe_dane['code']
    df = df.rename(columns={'no':'numer_tabeli', 'effectiveDate':'data', 'mid':'kurs_sredni'})
    df['data'] = pd.to_datetime(df["data"])
    df = df.sort_values("data")
    df['zmiana_dzienna_proc'] = (df['kurs_sredni'].pct_change()*100).round(4)
    df = df[['waluta', 'data', 'numer_tabeli', 'kurs_sredni', 'zmiana_dzienna_proc']]
    return df

def load_do_bazy(df: pd.DataFrame, sciezka_db: str = "waluty_nbp.db"):
    df['data'] = df['data'].dt.strftime('%Y-%m-%d')
    with sqlite3.connect(sciezka_db) as conn:
        try:
            stare_df = pd.read_sql_query("SELECT * FROM notowania_walut", conn)
            polaczone_df = pd.concat([stare_df, df], ignore_index=True)
            polaczone_df = polaczone_df.drop_duplicates(subset=['waluta', 'data'], keep='last')
        except Exception:
            polaczone_df = df.copy()

        polaczone_df = polaczone_df.sort_values(['waluta', 'data'])
        polaczone_df.to_sql('notowania_walut', conn, if_exists='replace', index=False)


if __name__ == "__main__":
    sciezka_bazy = "waluty_nbp.db"

    for kod in ["EUR", "USD", "CHF"]:
        surowe = extract_kursy(kod, dni=60)
        czysta_tabela = transform_kursy(surowe)
        load_do_bazy(czysta_tabela, sciezka_bazy)

    # Weryfikacja danych w bazie za pomocą SQL
    with sqlite3.connect(sciezka_bazy) as conn:
        raport = pd.read_sql_query("""
            SELECT 
                waluta, 
                COUNT(*) AS ile_dni, 
                ROUND(MIN(kurs_sredni), 4) AS min_kurs, 
                ROUND(MAX(kurs_sredni), 4) AS max_kurs 
            FROM notowania_walut 
            GROUP BY waluta
            ORDER BY waluta;
        """, conn)
        print(raport)