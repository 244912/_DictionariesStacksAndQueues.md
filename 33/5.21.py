import json

# 1. Tworzymy słownik z ulubioną książką/filmem (moje przykłady – zmień na swoje!)
ulubione = {
    "tytuł"        : "Harry Potter i Kamień Filozoficzny",
    "autor/reżyser": "J.K. Rowling",
    "rok"          : 1997,
    "gatunek"      : "fantasy",
    "ocena"        : 10,
    "już_przeczytane/obejrzane": True,
    "dlaczego_lubię": "Magia, przygoda i przyjaźń – najlepsza książka na świecie!"
}

# 2. Zapisujemy do pliku favorite.json – ładnie sformatowany
with open('favorite.json', 'w', encoding='utf-8') as plik:
    json.dump(ulubione, plik, indent=4, ensure_ascii=False)

print("Gotowe! Twoja ulubiona książka/film została zapisana do pliku favorite.json")