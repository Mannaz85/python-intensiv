""" 
Fließkommazahlen (float) IEEE 754
decimal - Modul (verlustlos mit Dezimalzahlen arbeiten)
isclose
"""
import math

x = 2.9
print("Datentyp von x:", type(x))


# ein Float nach Int konvertieren (Nachkommastellen werden abgeschnitten)
print(int(x))

# ein Float in einen String konvertieren
print(str(x))

print(0.1 + 0.1 + 0.1)

x = 0.1 + 0.1 + 0.1
if x == 0.3:
    print("das ist wahr")
else:
    print("das ist nicht wahr")

if math.isclose(0.3, x):
    print("x und 0.3 sind nah")