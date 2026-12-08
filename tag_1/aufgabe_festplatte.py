"""
Aufgabe:
Ein Server besitzt eine Festplatte.

Gib den Gesamtspeicher in GB und den bereits belegten Speicher
in GB ein.

Berechne, wie viel Speicherplatz noch frei ist.

Nutze Variablen, input(), int() und print().

Beispiel:
Bitte geben Sie den Gesamtspeicher ein: 500 # input()
Bitte geben Sie den belegten Speicher ein: 320

Freier Speicher: 180 GB
"""
gesamt_speicher = int(input("Bitte geben Sie den Gesamtspeicher ein:"))
belegt = int(input("Bitte geben Sie den belegten Speicher ein:"))

frei = gesamt_speicher - belegt
print("Freier Speicher:", frei)
