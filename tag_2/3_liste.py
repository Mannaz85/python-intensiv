"""
Datentyp Liste
"""
bob_note = 2
alice_note = 1
grumpy_note = 3

durchschnitt = (bob_note + alice_note + grumpy_note) / 3

# Good Practice: Listen nur vom selben Datentyp
fruits = ["apple", "pear"]
fruits_copy = fruits  # hier wird nur die Referenz auf die Liste kopieren

print("Datenbyp von fruits:", type(fruits))
print("Länge einer Liste:", len(fruits))
print("Erstes Element:", fruits[0])

# Prüfen, ob ein Element in der Liste
if "apple" in fruits:
    print("apple ist in der Liste")

# An eine Liste ein Element anhängen
fruits.append("Cherry")
print("Speicherbereich von fruits", hex(id(fruits)))
fruits.insert(0, "Banana")
print(fruits)
last_fruit = fruits.pop()
print(fruits)
last_fruit = fruits.pop()
print(fruits)
fruits.remove("Banana")
print(fruits)

# Zwei Möglichkeiten, eine Liste zu sortieren
numerische_liste = [234, 2, 52, 908, 21, 42]

# a) inplace Sortierung (absteigend mit reverse=True)
numerische_liste.sort(reverse=True) 
print(numerische_liste)

# b) via sorted neue Liste erzeugen
fruits.extend(["Banana", "Pineapple", "Grape", "pea"]) # extend hängt Liste an fruits an
sorted_liste = sorted(fruits)
print(sorted_liste)

print("B:", ord("B"))
print("a:", ord("a"))

fruits[0] = "Orange"
print(fruits)
print("Speicherbereich von fruits", hex(id(fruits)))

print("*" * 40)
print(fruits)
print(fruits_copy)
print(id(fruits))
print(id(fruits_copy))

##################################################
# einfacher filter
values = [1, 2, 3, 4]
filtered_values = []

for i in values:
    if i > 2:
        filtered_values.append(i)

