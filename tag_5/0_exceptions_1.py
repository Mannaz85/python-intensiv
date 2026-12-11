"""
Exceptions (Ausnahmen)

1. Fehlerart: Syntax-Error
2. Fehlerart: logische Fehler (Denkfehler)
3. Fehlerart: Laufzeitfehler (Runtime-Errors) => Exceptions
"""

user_input = "2"
alter = int(user_input)

# Beispiel für Herangehensweise
players = {
    "susanne": 10,
    "dennis": 3,
}

# LBYL (look before you leap), klassische Herangehensweise
if "sebastian" in players:
    punkte = players["sebastian"]
else:
    print("sebastian not found")

# (EAFP) It is easier to ask forgiveness
# erstmal die problematische Aktion durchführen
# und wenn sie schiefgeht, drauf reagieren
try:
    x = 42
    punkte = players["sebastian"]  # hier tritt Fehler
    y = 22
except:
    print("sebastian not found")

print("x:", x)
# y existiert nicht, weil der Fehler vor der Initialisierung von y abgebrochen ist
# print("y:", y)
