import numpy as np

# swiat
SWIAT_WYSOKOSC = 3
SWIAT_SZEROKOSC = 50

# czlowiek
CZLOWIEK_START = 0
CZLOWIEK_META = SWIAT_SZEROKOSC
CZLOWIEK_WYSOKOSC = 1.8
CZLOWIEK_SZEROKOSC = 0.3

# deszcz
PREDKOSC_KROPLI = 9  # [m/s]

KROPLE_NA_SEKUNDE = 1000

DT = 0.01  # [s]
KROPLE_NA_KROK = KROPLE_NA_SEKUNDE * DT

# symulacja
POWTORZENIA = 5
CZLOWIEK_TEMPO = [0.5, 1, 2, 4, 10, 20, 40, 100, 200, 500]


def symuluj(v):
    X_rain = np.array([])
    Y_rain = np.array([])
    czlowiek_x = CZLOWIEK_START
    licznik_trafien = 0
    opoznienie = SWIAT_WYSOKOSC / PREDKOSC_KROPLI + 2 * DT
    licznik_krokow = 0
    czas = 0
    ile_kropel = int(KROPLE_NA_KROK)

    while czlowiek_x < CZLOWIEK_META:
        x_nowe = np.random.uniform(0, SWIAT_SZEROKOSC, ile_kropel)
        y_nowe = np.full(ile_kropel, SWIAT_WYSOKOSC)

        X_rain = np.concatenate([X_rain, x_nowe])
        Y_rain = np.concatenate([Y_rain, y_nowe])

        Y_rain = Y_rain - PREDKOSC_KROPLI * DT

        nad_ziemia = Y_rain > 0
        X_rain = X_rain[nad_ziemia]
        Y_rain = Y_rain[nad_ziemia]

        stary_x = czlowiek_x

        if czas >= opoznienie:
            czlowiek_x = czlowiek_x + v * DT

        trafione = (
            (X_rain <= czlowiek_x)
            & (X_rain >= stary_x - CZLOWIEK_SZEROKOSC)
            & (Y_rain <= CZLOWIEK_WYSOKOSC)
        )

        poza_czlowiekiem = ~trafione
        X_rain = X_rain[poza_czlowiekiem]
        Y_rain = Y_rain[poza_czlowiekiem]

        licznik_trafien += trafione.sum()

        licznik_krokow += 1
        czas += DT

    return czlowiek_x, licznik_krokow, czas, licznik_trafien


for v in CZLOWIEK_TEMPO:

    wyniki = []

    for p in range(POWTORZENIA):

        pozycja, kroki, czas, licznik_trafien = symuluj(v)

        wyniki.append(licznik_trafien)

    srednia = np.mean(wyniki)

    od_gory = (
        KROPLE_NA_SEKUNDE / SWIAT_SZEROKOSC * CZLOWIEK_SZEROKOSC * SWIAT_SZEROKOSC / v
    )
    od_przodu = (
        KROPLE_NA_SEKUNDE
        / SWIAT_SZEROKOSC
        / PREDKOSC_KROPLI
        * CZLOWIEK_WYSOKOSC
        * SWIAT_SZEROKOSC
    )
    wzor = od_gory + od_przodu

    print(f"Predkosc: ! {v} ! Srednia liczba trafien: ! {srednia} !, wzor: ! {wzor} !")
