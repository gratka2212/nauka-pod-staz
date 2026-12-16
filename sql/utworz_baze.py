import sqlite3
import pandas as pd
import numpy as np

rng = np.random.default_rng(seed=100)

# 1. Tabela dzialy (5 działów - jeden celowo nie ma żadnego pracownika!)
dzialy = pd.DataFrame({
    "id_dzialu":[1, 2, 3, 4, 5],
    "nazwa_dzialu": ["AI Research", "Data Engineering", "Backend", "QA", "Blockchain"],
    "budzet_roczny": [1200000, 1500000, 1100000, 600000, 800000]
})

# 2. Tabela pracownicy (25 pracowników)
pracownicy = pd.DataFrame({
    "id_pracownika": range(101, 126),
    "imie_nazwisko": [f"Pracownik_{i}" for i in range(1, 26)],
    "id_dzialu": rng.choice([1, 2, 3, 4], size=25), # celowo brak działu 5
    "poziom": rng.choice(["Junior", "Mid", "Senior"], size=25, p=[0.4, 0.4, 0.2]),
    "wynagrodzenie": rng.integers(60, 260, size=25) * 100, # kwoty od 6000 do 25900
    "data_zatrudnienia": pd.date_range("2022-01-01", periods=25, freq="45D").astype(str)
})

# 3. Tabela projekty (40 wpisów przypisania godzin do projektów)
projekty = pd.DataFrame({
    "id_wpisu": range(1, 41),
    "id_pracownika": rng.choice(range(101, 121), size=40), # pracownicy 121-125 nie mają projektów
    "nazwa_projektu": rng.choice(["System_RAG", "Hurtownia_Danych", "API_Sklepu", "Model_Scoringowy"], size=40),
    "godziny": rng.integers(10, 120, size=40),
    "status": rng.choice(["Aktywny", "Zakonczony"], size=40, p=[0.6, 0.4])
})

with sqlite3.connect("firma_tech.db") as conn:
    dzialy.to_sql("dzialy", conn, if_exists="replace", index=False)
    pracownicy.to_sql("pracownicy", conn, if_exists="replace", index=False)
    projekty.to_sql("projekty", conn, if_exists="replace", index=False)

print("Baza testowa firma_tech.db gotowa!")
