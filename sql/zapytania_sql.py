import sqlite3
import pandas as pd

def uruchom_sql(zapytanie: str):
    with sqlite3.connect("sql/firma_tech.db") as conn:
        wynik = pd.read_sql_query(zapytanie, conn)
    print(wynik)
    print("-" * 50)

def uruchom_sql1(zapytanie: str):
    with sqlite3.connect("sql/subskrypcje.db") as conn:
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
# uruchom_sql(q5)

Q1 = """
SELECT
    u1.id_uzytkownika,
        u1.email,
        u1.plan,
        u2.email AS email_polecajacego
    FROM uzytkownicy u1
        LEFT JOIN uzytkownicy u2 
            ON u1.id_polecajacego = u2.id_uzytkownika
    WHERE u1.id_polecajacego IS NOT NULL
    ORDER BY u1.id_uzytkownika ASC;
    """
Q2 = """
    WITH miesieczne_przychody AS (
    SELECT
        strftime('%Y-%m', data_platnosci) AS miesiac,
        SUM(kwota) AS przychod
    FROM platnosci
    WHERE LOWER(status) = "sukces"
    GROUP BY miesiac
    )
    SELECT
        miesiac,
        przychod,
        LAG(przychod, 1) OVER (ORDER BY miesiac) AS przychod_poprzedni_miesiac,
        przychod - LAG(przychod, 1) OVER (ORDER BY miesiac) AS roznica_mdm
    FROM miesieczne_przychody
    ORDER BY miesiac;
    """
Q3 = """
    SELECT
        u.id_uzytkownika,
        u.email,
        u.plan,
        COALESCE(SUM(p.kwota), 0.0) AS suma_wplat
    FROM uzytkownicy u
        LEFT JOIN platnosci p
            ON u.id_uzytkownika = p.id_uzytkownika
            AND LOWER(p.status) = 'sukces'
    GROUP BY u.id_uzytkownika, u.email, u.plan
    ORDER BY suma_wplat DESC, u.id_uzytkownika ASC;
    """
Q4 = """
    with daty_logowania AS(
    SELECT
        u.id_uzytkownika,
        l.data_logowania AS ostatnie_logowanie,
        LAG(l.data_logowania, 1) OVER(PARTITION BY l.id_uzytkownika ORDER BY l.data_logowania ASC) AS przedostatnie_logowanie,
        julianday(l.data_logowania)-julianday(LAG(l.data_logowania, 1) OVER (
                PARTITION BY l.id_uzytkownika 
                ORDER BY l.data_logowania ASC)) AS roznica_dat
    FROM uzytkownicy u
        LEFT JOIN logowania l
            ON u.id_uzytkownika = l.id_uzytkownika
    ) 
    SELECT
        id_uzytkownika,
        ROUND(AVG(roznica_dat), 2) AS sredni_czas_miedzy_logowaniami
    FROM daty_logowania
    GROUP BY id_uzytkownika
    HAVING COUNT(ostatnie_logowanie) >= 5
    ORDER BY sredni_czas_miedzy_logowaniami ASC
    """
Q5="""
WITH sumy_uzytkownikow AS(
    SELECT
        u.id_uzytkownika,
        u.email,
        u.kraj,
        SUM(p.kwota) AS suma_wplat
    FROM uzytkownicy u 
        JOIN platnosci p
            ON u.id_uzytkownika = p.id_uzytkownika
    WHERE LOWER(p.status) = 'sukces'
    GROUP BY u.id_uzytkownika, u.email, u.kraj
),
    statystyki AS(
    SELECT
        id_uzytkownika,
        email,
        kraj,
        suma_wplat,
        ROUND(AVG(suma_wplat) OVER (), 2) AS srednia_wszystkich_placacych
    FROM sumy_uzytkownikow
)
SELECT
    id_uzytkownika,
    email,
    kraj,
    suma_wplat,
    srednia_wszystkich_placacych
FROM statystyki
WHERE suma_wplat > srednia_wszystkich_placacych
ORDER BY suma_wplat DESC
"""
# uruchom_sql1(Q1)
# uruchom_sql1(Q2)
# uruchom_sql1(Q3)
# uruchom_sql1(Q4)
uruchom_sql1(Q5)