import sqlite3
import pandas as pd
import numpy as np

rng = np.random.default_rng(seed=777)

# 1. Tabela uzytkownicy (30 użytkowników, niektórzy zostali poleceni przez innych - id_polecajacego)
uzytkownicy = pd.DataFrame({
    "id_uzytkownika": range(1, 31),
    "email": [f"user{i}@domena.pl" for i in range(1, 31)],
    "kraj": rng.choice(["PL", "DE", "UK", "US"], size=30, p=[0.4, 0.25, 0.2, 0.15]),
    "plan": rng.choice(["Free", "Pro", "Enterprise"], size=30, p=[0.3, 0.5, 0.2]),
    "data_rejestracji": pd.date_range("2025-10-01", periods=30, freq="4D").astype(str),
    "id_polecajacego": [None, None, 1, 1, 2, None, 3, 1, None, 4,
                        2, 5, None, None, 7, 8, None, 1, 3, None,
                        10, 12, None, 15, 2, None, 18, 20, None, 1]
})

# 2. Tabela platnosci (120 transakcji w różnych miesiącach 2026 roku)
platnosci = pd.DataFrame({
    "id_platnosci": range(501, 621),
    "id_uzytkownika": rng.choice(range(1, 26), size=120), # userzy 26-30 nie płacili
    "kwota": rng.choice([49.0, 99.0, 299.0], size=120, p=[0.5, 0.35, 0.15]),
    "data_platnosci": pd.date_range("2026-01-02", periods=120, freq="36h").astype(str),
    "status": rng.choice(["Sukces", "Odrzucona", "Zwrot"], size=120, p=[0.8, 0.12, 0.08])
})

# 3. Tabela logowania (200 logowań użytkowników)
logowania = pd.DataFrame({
    "id_logowania": range(1, 201),
    "id_uzytkownika": rng.choice(range(1, 31), size=200),
    "czas_sesji_min": rng.integers(2, 180, size=200),
    "data_logowania": pd.date_range("2026-01-01", periods=200, freq="18h").astype(str)
})

with sqlite3.connect("subskrypcje.db") as conn:
    uzytkownicy.to_sql("uzytkownicy", conn, if_exists="replace", index=False)
    platnosci.to_sql("platnosci", conn, if_exists="replace", index=False)
    logowania.to_sql("logowania", conn, if_exists="replace", index=False)

print("Baza treningowa subskrypcje.db gotowa!")
