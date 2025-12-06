def odwroc(tekst):
    stos = []                

    
    for literka in tekst:
        stos.append(literka)

    odwrocony = ''
    while stos:              
        odwrocony = odwrocony + stos.pop()

    return odwrocony

# Program główny
tekst = input('Wpisz dowolny tekst: ')

wynik = odwroc(tekst)

print('Odwstecz:', wynik)