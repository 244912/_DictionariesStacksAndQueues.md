# Ten program tworzy słownik z cechami telefonu i wypisuje je pętlą.

mobile = {
    "OS": "Android",
    "Marka": "Samsung",
    "Model": "Galaxy S23",
    "Kolor": "Czarny",
    "Pamiec": "256 GB",
    "Aparat": "50 MP"
}

for key, value in mobile.items():
    print(f"{key} : {value}")