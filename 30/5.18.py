import json

# Wczytujemy dane o psach z pliku
with open('dogs.json', 'r', encoding='utf-8') as plik:
    psy = json.load(plik)

print("=== PSY MŁODSZE NIŻ 5 LAT ===")
print()

for pies in psy:
    if pies["age"] < 5:               # tylko młodsze niż 5 lat
        print("Imię psa   :", pies["name"])
        print("Rasa       :", pies["breed"])
        print("Wiek       :", pies["age"], "lat")
        print("Waga       :", pies["weight_kg"], "kg")
        print("Właściciel :", pies["owner"])
        print("Szczepiony :", pies["vaccinated"])
        print("---------------------")

print("Koniec")