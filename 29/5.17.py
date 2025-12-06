import json

with open('cities.json', 'r', encoding='utf-8') as plik:
    miasta = json.load(plik)


for m in miasta:
    print("MIASTO")
    print("Miasto       :", m["city"])
    print("Ludność      :", m["population"])
    print("Województwo  :", m["voivodeship"])
    print("Powierzchnia :", m["area_km2"], "km²")
    print("---")   