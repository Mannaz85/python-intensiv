"""
Funktionen
"""


def greet(name, age):
    print(f"{name} sagt Hallo und ich bin {age} Jahre alt")


greet("bob", 42)  # bob
greet("alice", 31)  # alice


def summe(a, b):
    return a + b


result = summe(3, 4)
print(f"Result: {result}")

result = summe(13, 4)
print(f"Result: {result}")


# Aufgabe: Rauminhalt a, b, c
# result = rauminhalt(2, 3, 4)
# Zusatzaufgabe: wenn a, b oder c < 0, Funktion soll 0 zurückgeben
def volume(a, b, c):
    if a < 0 or b < 0 or c < 0:
        return 0

    return a * b * c


print(f"Ergebnis: {volume(1, 2, -3)} m³")
