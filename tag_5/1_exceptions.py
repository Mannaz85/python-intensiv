"""
Beispiel eines ValueErrors
"""
# User soll eine Körpergröße eingeben in Meter, zb. 1.8 Meter (float)

while True:
    user_input = input("Bitte Körpergröße eingeben in Meter:")
    try:
        size = float(user_input)  # ValueError
        break
    except Exception as e:
        print(str(e))

print(f"Die Körpergröße ist {size}")

# TypeError tritt auf, wenn der Typ nicht stimmt
# float([1, 2]) # TypeError

# NameError: Variable ist im Scope nicht definiert
# print(haus) NameError: name 'haus' is not defined

# AttributeError: einem Objekt fehlt das Attribut
d = [1, 1]
# d.name # AttributeError: 'list' object has no attribute 'name'
