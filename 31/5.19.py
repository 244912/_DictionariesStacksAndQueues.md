import json

# Funkcja: wczytuje dane z pliku
def wczytaj_dane():
    with open('reservations.json', 'r', encoding='utf-8') as plik:
        dane = json.load(plik)
        return dane["reservations"]      


def podsumuj(rezerwacje):
    ile_wszystkich = len(rezerwacje)

    oplacone = 0
    nieoplacone = 0
    kwota_oplacone = 0
    kwota_nieoplacone = 0

    for r in rezerwacje:
        cena_calkowita = r["nights"] * r["price_per_night"]   

        if r["paid"] == True:
            oplacone += 1
            kwota_oplacone += cena_calkowita
        else:
            nieoplacone += 1
            kwota_nieoplacone += cena_calkowita

    return ile_wszystkich, oplacone, nieoplacone, kwota_oplacone, kwota_nieoplacone

# Główny program
print("PODSUMOWANIE REZERWACJI HOTELOWYCH")
print("=" * 45)

lista = wczytaj_dane()
wszystkie, opl, nieopl, suma_opl, suma_nieopl = podsumuj(lista)

print(f"Liczba pokoi                    : {wszystkie}")
print(f"Liczba opłaconych rezerwacji     : {opl}")
print(f"Liczba nieopłaconych rezerwacji  : {nieopl}")
print(f"Całkowita wartość opłaconych     : {suma_opl} zł")
print(f"Całkowita wartość nieopłaconych  : {suma_nieopl} zł")

print("\nGotowe!")