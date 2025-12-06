# Program zamienia liczbę dziesiętną na binarną używając stosu.

def na_binarny(liczba):
    stos = []

    
    temp_liczba = liczba
    while temp_liczba > 0:
        reszta = temp_liczba % 2
        stos.append(reszta)
        temp_liczba = temp_liczba // 2

    
    wynik_binarny = ""
    while len(stos) > 0:
        cyfra = stos.pop()
        wynik_binarny += str(cyfra)

    
    if wynik_binarny == "":
        wynik_binarny = "0"

    return wynik_binarny


liczba_naturalna = 18
wynik = na_binarny(liczba_naturalna)

print(f"Natural number: {liczba_naturalna}")
print(f"Binary number: {wynik}")