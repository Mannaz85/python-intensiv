"""
Strings formatieren und Membership Operator
"""

# Membership Operator in
product_id = "AX-343-UI"
if "343" in product_id:
    print("343 wurde gefunden")


name = "Alice"
age = 42
print("Der User", name, "ist", age, "Jahre alt")

# der f-String definiert Platzhalte, in den die Variablen name und age gerendert werden
formattiert = f"Der User {name} ist {age} Jahre alt"
print(formattiert)

zahl = 1 / 3
print(f"Die Zahl ist {1.99:.2f}")
print(f"{10:x}") # die Zahl 10 im Hexadezimalsystem darstellen
