from collections import deque

kolejka = deque()      
numer = 1               

print("=== Obsługa klientów ===")
print("Wpisz: n – nowy klient")
print("      o – obsłuż następnego")
print("      k – koniec")

while True:
    co = input("\nCo robimy? (n/o/k): ").lower()

    if co == "n":                    
        kolejka.append(numer)
        print(f"→ Klient nr {numer} dostał bilecik i czeka")
        numer = numer + 1

    elif co == "o":                  
        if kolejka:                  
            klient = kolejka.popleft()
            print(f"→ Obsługuję klienta nr {klient}")
        else:
            print("→ Nikogo nie ma w kolejce!")

    elif co == "k":
        print("Do widzenia!")
        break

    else:
        print("Wpisz tylko n, o albo k")