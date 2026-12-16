import sqlite3
import pandas as pd

def uruchom_sql(zapytanie: str):
    with sqlite3.connect("sql/firma_tech.db") as conn:
        wynik = pd.read_sql_query(zapytanie, conn)
    print(wynik)
    print("-" * 50)

q1 = """
SELECT
    d.nazwa_dzialu, 
    COUNT(p.id_pracownika) AS ilosc_pracowników, 
    ROUND(AVG(p.wynagrodzenie), 2) AS srednie_wynagrodzenie
FROM pracownicy p
    JOIN dzialy d
        ON p.id_dzialu = d.id_dzialu
GROUP BY d.nazwa_dzialu
HAVING AVG(p.wynagrodzenie) > 14000
AND COUNT(p.id_pracownika) >= 4
ORDER BY ROUND(AVG(p.wynagrodzenie), 2) DESC;
"""
q2 = """
SELECT p.id_pracownika,
    p.imie_nazwisko,
    p.poziom,
    d.nazwa_dzialu,
FROM pracownicy p
    JOIN dzialy d
        ON p.id_dzialu = d.id_dzialu
    LEFT JOIN projekty pr
        ON p.id_pracownika = pr.id_pracownika
WHERE pr.nazwa_projektu IS NULL
ORDER BY p.id_pracownika ASC;
"""
q3 = """
SELECT
pr.nazwa_projektu,
SUM(CASE WHEN pr.status LIKE "aktywny" THEN pr.godziny ELSE 0 END) AS godziny_aktywne,
SUM(CASE WHEN pr.status LIKE "zakonczony" THEN pr.godziny ELSE 0 END) AS godziny_zakonczone,
SUM(pr.godziny) AS godziny_razem
FROM projekty pr
GROUP BY pr.nazwa_projektu
ORDER BY godziny_razem DESC;
"""
q4 = """
WITH ranking_plac AS (
    SELECT
        p.poziom,
        p.imie_nazwisko,
        p.wynagrodzenie,
        DENSE_RANK() OVER (PARTITION BY p.poziom ORDER BY p.wynagrodzenie DESC) AS pozycja_w_rankingu
    FROM pracownicy p
) 
SELECT
    poziom,
    imie_nazwisko,
    wynagrodzenie,
    pozycja_W_rankingu
FROM ranking_plac
WHERE pozycja_w_rankingu <= 2
ORDER BY poziom, pozycja_w_rankingu;
"""
q5 = """
SELECT
    p.imie_nazwisko,
    d.nazwa_dzialu,
    p.wynagrodzenie,
    ROUND(AVG(p.wynagrodzenie) OVER (PARTITION BY d.nazwa_dzialu), 2) AS srednie_wynagrodzenie,
    p.wynagrodzenie - ROUND(AVG(p.wynagrodzenie) OVER (PARTITION BY d.nazwa_dzialu), 2) AS roznica
FROM pracownicy p
    JOIN dzialy d
        ON p.id_dzialu = d.id_dzialu
ORDER BY d.nazwa_dzialu ASC, roznica DESC;
"""
# uruchom_sql(q1)
# uruchom_sql(q2)
# uruchom_sql(q3)
# uruchom_sql(q4)
uruchom_sql(q5)