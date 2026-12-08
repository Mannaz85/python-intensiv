"""
Iteration: Keywords break und continue

break: Beendet die akutelle Iteration (Schleife). Notwendig, um eine Suche nicht unnötig weiterzumachen
"""

# Kaninchen aus Watership Down
rabbits = [
    "fiver34",
    "hazel29",
    "bigwig89",
    "blackberry32",
    "buckthorn23",
    "dandelion21",
    "pipkin99",
    "silver22",
    "corn23",
    "hawkbit02",
    "speedwell99",
    "strawberry21",
]
found = False

# Wir suchen nach einem Kaninchen namens "silver", wenn wir es gefunden haben, brechen wir ab mit break
for rabbit in rabbits:
    if rabbit.startswith("silvers"):
        print(rabbit)
        found = True
        break

# found Auswerten: wenn found = False, soll eine Meldung kommen
if not found:
    print("Rabbit not found")


print("*" * 40)

# Pythonische Variante der Suche: wenn der Loop nicht mit break abgebrochen wird
# wird else ausgeführt
for rabbit in rabbits:
    if rabbit.startswith("silvers"):
        print(rabbit)
        break
else:
    print("Rabbit not found") # break wurde nicht ausgeführt


# continue: breche den aktuell Schleifendurchlauf ab
measurements = [12, 15, -1, 18, -1, 21]

for value in measurements:
    
    if value < 0:
        continue
    
    print("Gültiger Messwert:", value)
    print("messwert verarbeiten..")