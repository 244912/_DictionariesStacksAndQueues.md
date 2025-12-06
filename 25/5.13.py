print("Kalkulator ONP – wpisuj liczby, + - * / albo =")

stos = []         

while True:
    x = input("Wpisz: ").strip()

    if x == "=":                    
        if stos:
            print("Wynik =", stos[-1])
        break

    elif x in "+-*/":               
        b = stos.pop()              
        a = stos.pop()              

        if x == "+":   wynik = a + b
        if x == "-":   wynik = a - b
        if x == "*":   wynik = a * b
        if x == "/":   wynik = a / b

        stos.append(wynik)         

    else:                          
        stos.append(float(x))       

print("Koniec!")