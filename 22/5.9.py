# Słownik: kod województwa → nazwa
woj = {}

with open('province.csv', encoding='utf-8') as plik:
    next(plik)                    
    for linia in plik:
        kod, nazwa = linia.strip().split(',')
        woj[kod] = nazwa

ile = {}

with open('vehicle.txt', encoding='utf-8') as plik:
    for linia in plik:
        nr = linia.strip().upper()
        if nr == '':
            continue

        znaleziono = False
        for n in [3, 2, 1]:
            if len(nr) >= n:
                kod = nr[:n]
                if kod in woj:
                    nazwa = woj[kod]
                    if nazwa in ile:
                        ile[nazwa] += 1
                    else:
                        ile[nazwa] = 1
                    znaleziono = True
                    break

        if not znaleziono:
            ile['Inne'] = ile.get('Inne', 0) + 1

print('Ile aut z województwa:')
for w in sorted(ile):
    print(w, '→', ile[w])