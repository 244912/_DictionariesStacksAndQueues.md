import json

# 1. Czytamy plik (jeśli nie ma – robimy pusty słownik)
try:
    with open('voting.json', encoding='utf-8') as plik:
        glosy = json.load(plik)
except:
    glosy = {}               # pusty słownik, jak plik nie istnieje

# 2. Pytamy użytkownika na kogo głosuje
osoba = input('Na kogo głosujesz? ').strip()

# 3. Zwiększamy licznik (jak nie ma osoby – dodajemy z 1 głosem)
if osoba in glosy:
    glosy[osoba] = glosy[osoba] + 1
else:
    glosy[osoba] = 1

# 4. Zapisujemy wszystko z powrotem do pliku
with open('voting.json', 'w', encoding='utf-8') as plik:
    json.dump(glosy, plik, ensure_ascii=False, indent=4)

print('Dzięki! Głos na', osoba, 'został zapisany')