# Ten program sumuje ceny ubrań, a następnie obniża każdą cenę o 10% i sumuje je ponownie.

price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

print("--- Ceny przed rabatem ---")
suma_przed = 0

for towar, cena in price_list.items():
    print(f"{towar} : {cena}")
    suma_przed += cena

print(f"Razem przed rabatem: {round(suma_przed, 2)}")
print()


print("--- Ceny po rabacie ---")
suma_po = 0

for towar in price_list:
    stara_cena = price_list[towar]
    nowa_cena = stara_cena * 0.90 
    
    price_list[towar] = round(nowa_cena, 2)
    
    print(f"{towar} : {price_list[towar]}")
    suma_po += price_list[towar]

print(f"Razem po rabacie: {round(suma_po, 2)}")