"""
Funktionsargumente
"""

x = [1, 2, 3]


# Beispiel für eine Funktion mit 2 Parametern
def sync_database(db_name, force):
    print(db_name, force)


# positionelle Argumente
sync_database("dbtest", True)

# Keyword Argumente
sync_database(db_name="dbtest", force=True)
sync_database(force=True, db_name="dbtest")

# Keyword Argument in einer built-in Funktionen
print("Hallo", "Welt", sep="", end="")


# Funktion Rauminhalt mit 3 Parametern
def rauminhalt(a, b, c):
    return a * b * c


print(rauminhalt(a=2, b=4, c=3))
