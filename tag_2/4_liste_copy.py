"""
Listen (und andere verändliche Datentypen) kopieren

a) flache Kopie kopiert nur unveränderliche Datentypen echt, 
bei verändlichen Datentypen wird nur die Referenz kopiert

b) tiefe Kopie kopiert rekursiv alle Datenstrukturen, auch 
verschachtelte Listen. Das geht mit der Funktion deepcopy aus dem copy modul

https://python-intensiv.friendlybytes.net/03-bedingungen-listen-und-schleifen/?h=dee#ref-section-1338
"""
from copy import deepcopy

values = [1, 2, 3]
values_neu = values # Referenz auf Liste kopiert

# a) copy macht eine flache Kopie
values_copy = values.copy()
values.append(99)
print("values:", values)
print("values_copy:", values_copy)

# Matrix (Liste von Listen) Numpy: linare Algebra (Vektoren, Matrizen)
m = [
    [1, 2],
    [3, 4]
]
# b) eine tiefe Kopie macht eine echte, rekursive Kopie
print(m, len(m))
m_copy = deepcopy(m)

# dank deepcopy wird m_copy nicht verändert
m[0][0] = 99
print(m_copy)