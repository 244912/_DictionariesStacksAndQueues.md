# Program oblicza średnie ceny hoteli w Krakowie i Sopocie oraz je porównuje

def hotel_list(hotels):
    """Zwraca ciąg nazw hoteli oddzielonych przecinkami."""
    names = []
    for hotel in hotels:
        names.append(hotel["name"])
    return ", ".join(names)

def avg_price(hotels):
    """Zwraca średnią cenę pokoju zaokrągloną do liczby całkowitej."""
    if not hotels:
        return 0
    total_price = 0
    for hotel in hotels:
        total_price += hotel["price"]
    average = total_price / len(hotels)
    return round(average)

# Dane wejściowe
hotels_in_Krakow = [
   {"name": "Sky", "price": 320.00},
   {"name": "Metropol", "price": 480.00},
   {"name": "New Port", "price": 420.00},
   {"name": "Aparthotel", "price": 390.00}
]

hotels_in_Sopot = [
   {"name": "Focus", "price": 510.00},
   {"name": "Aqua", "price": 345.00},
   {"name": "La Boutique", "price": 390.00},
   {"name": "Marina", "price": 410.00}
]

krakow_names = hotel_list(hotels_in_Krakow)
krakow_avg = avg_price(hotels_in_Krakow)

print(f"Hotels in Krakow: {krakow_names}")
print(f"Average hotel price in Krakow: {krakow_avg}")

sopot_names = hotel_list(hotels_in_Sopot)
sopot_avg = avg_price(hotels_in_Sopot)

print(f"Hotels in Sopot: {sopot_names}")
print(f"Average hotel price in Sopot: {sopot_avg}")

# Porównanie cen
if krakow_avg < sopot_avg:
    print("Cheaper hotels in: Krakow")
elif sopot_avg < krakow_avg:
    print("Cheaper hotels in: Sopot")
else:
    print("Cheaper hotels in: Same price")