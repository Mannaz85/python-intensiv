"""
Dictionary: Key-Value Speicher
Zusammenhängende Daten speichern
"""
# Beispiel Spieler in einem Game (Index 0 Lifepoints, Index 1 Power, Index 2 Speed)
player = [120, 20, 89]

print("Lifepoints: ", player[0])

# Ein Dict, das einen Player mit 3 Attributen definiert.
player = {
    "lifepoints": 120,
    "power": 3,
    "speed": 2,
    (1, 2): 42,
}

# auf Wert via Key zugreifen
print(player["lifepoints"]) # player[3240920135584557828]

# Key speed ist im Player dict enthalten
if "speed" in player:
    print(player["speed"])

# player["name"] # KeyError, weil Key name im player-dict nicht enthalten
print(hash("lifepoints"))
print(player["lifepoints"])
# print(hash([1, 2, 3]))
print("Zugriff via tuple:", player[(1,2)])

# Deutsch-Englisch Wörterbuch
de_en = {
    "Katze": "catfisch",
    "Hund": "dog",
    "Maus": "mouse",
}

if "Katze" in de_en:
    print("Katze auf englisch:", de_en["Katze"])

# Neues Key - Value Päärchen eintragen
de_en["Vogel"] = "bird"
# einen Key auslesen
print("Vogel Key lesen:", de_en["Vogel"])

de_en.update({"Elefant": "elephant", "Leguan": "leguano"})
print(de_en)

# Über alle Keys iterieren und die Values dazu ausgeben
for deutscher_key in de_en:
    print(deutscher_key, "=>", de_en[deutscher_key]) 

# via dict-Methode items(), diese liefert pro Iterationsschritt ein Key-Value Päärchen
for key, value in de_en.items():
    print(key, "==>", value) 


social_security = {
    "AB-342-23": {
        "name": "Bob",
    },
    "AB-342-24": {
        "name": "Alice",
    },
}

# Erstelle ein Dictionary population
# Key: Stadtname, Value Einwohnerzahl (Berlin: 3.9)
# Zusatz: füge via update zwei neue Städte ein (Paris, Tokio)
# Iteriere über die Key-Value Paare und gebe Stadtname und Einwohnerzahl aus (paris: 3.7, tokio: 40.0)

population = {
    "Berlin": 3.9
}
population.update({"Paris": 3, "Tokio": 8})
for name, einwohnerzahl in population.items():
    print(f"{name}: {einwohnerzahl}")


#############################################
computers = [
    {
        "name": "PC-01",
        "department": "IT",
        "software": ["Python", "VS Code", "Git", "Firefox"],
    },
    {
        "name": "PC-02",
        "department": "Verwaltung",
        "software": ["Excel", "Word", "Firefox"],
    },
    {
        "name": "PC-03",
        "department": "IT",
        "software": ["Python", "VS Code", "Git", "Chrome"],
    },
    {
        "name": "PC-04",
        "department": "Buchhaltung",
        "software": ["Excel", "Word", "SAP"],
    },
    {"name": "PC-05", "department": "IT", "software": ["Python", "Git", "Firefox"]},
]



print("*" * 40)
for computer in computers:
    if computer["name"] == "PC-01":
        print(computer)
        break

# hier ist computers ein dict, also kann ich per Key drauf zugreifen
computers = {
    "PC-01": {
        "department": "IT",
        "software": ["Python", "VS Code", "Git", "Firefox"],
    },
    "PC-02": {
        "department": "Verwaltung",
        "software": ["Excel", "Word", "Firefox"],
    },
}
print(computers["PC-01"])