# Program sprawdza poprawność nawiasów używając zwykłej listy jako stosu.

def sprawdz_nawiasy(wyrazenie):
    stos = []
    
    for znak in wyrazenie:
        if znak in "({[":
            stos.append(znak)
        elif znak in ")}]":
            if not stos:
                return False
            
            ostatni = stos.pop()
            
            if znak == ")" and ostatni != "(": return False
            if znak == "]" and ostatni != "[": return False
            if znak == "}" and ostatni != "{": return False
            
    return len(stos) == 0

print(sprawdz_nawiasy("[(2+3)*4+5]/6-{(7*8)+[4]}"))
print(sprawdz_nawiasy("[(2+3]/4)"))
print(sprawdz_nawiasy("(2-3*4+(5/6)"))