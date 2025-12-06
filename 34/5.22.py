import json

product = {}


product["nazwa"] = input("Nazwa produktu: ").strip()

cena = float(input("Cena (np. 29.99): "))
product["cena"] = round(cena, 2)          

zapłacono = input("Zapłacono? (tak/nie): ").strip().lower()
if zapłacono == "tak":
    product["zaplacono"] = True
else:
    product["zaplacono"] = False


with open('product.json', 'w', encoding='utf-8') as plik:
    json.dump(product, plik, indent=4, ensure_ascii=False)

print("\nProdukt został zapisany do pliku product.json!")
print("Zawartość pliku:")
print(product)