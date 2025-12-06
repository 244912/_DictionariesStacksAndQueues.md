import json

# Otwieramy plik i wczytujemy dane
with open('computer.json', encoding='utf-8') as plik:
    komputer = json.load(plik)

# Pokazujemy wszystko ładnie, linijka po linijce
print("=== DANE KOMPUTERA ===")
for klucz, wartosc in komputer.items():
    print(klucz, ":", wartosc)

print("=== KONIEC ===")