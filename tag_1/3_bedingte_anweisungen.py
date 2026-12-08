"""
Bedingte Anweisungen: Aussagen können wahr oder falsch sein.
3 > 4 => falsche Aussage

Arithmetische Vergleichsoperatoren
>=, > größergleich, größer
<=, < kleinergleich, kleiner
== gleich
"""
active = False
print("Datentyp von active:", type(active)) # Objekt der Klasse bool

# Vergleich von x und y
x = 10
y = 10
print("x == y", x == y) # True

temperature = 32
# if-Block wird True, wenn temperatur größer gleich 30
if temperature >= 30:
    print("es ist heiss")

if True:
    print("Wird immer ausgeführt")

# age wurde User-Input erhoben
age = int(input("Bitte gib dein Alter ein:"))
if age >= 18:
    print("Du darfst das Lokal betreten")
else:
    print("Du musst nach Hause gehen")


score = 89
if score >= 90:
    print("Sehr gut")
elif score >= 70:
    print("Mittel gut")
else:
    print("Schlechte Note")


# Aufgabe: User gibt eine Stadt eingeben (input)
# wenn München, Ausgabe: Oktoberfest
# wenn Hamburg, Ausgabe: Fischmarkt
# ansonsten: Ausgabe nix los 
# city == "Hamburg"
city = input("Bitte gebe die Stadt ein: ")
if city == "München":
    print("Oktoberfest")
elif city == "Hamburg":
    print("Fischmarkt")
else:
    print("Nix los")