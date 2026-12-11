"""
Defintion und Erstellen einer Produktklasse

Product
Eigenschaften: name, price, quantity

Python
Erstelle mir eine Klasse Produkt mit den
Eigenschaften: name, price, quantity

Erstelle nur die Klasse und keine Objekte.
Nutze typehints und docstring
"""


class Produkt:
    """
    Repräsentiert ein Produkt.

    Args:
        name (str): Name des Produkts.
        price (float): Preis des Produkts.
        quantity (int): Menge des Produkts.
    """

    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self) -> float:
        """Berechnet den Gesamtpreis aus price und quantity."""
        return self.price * self.quantity


# Rohdaten: Eine Zeile aus einer CSV Datei
csv_string = "Zahnspülung Aldi,23.2,40"
name, price, quantity = csv_string.split(",")  # Entpacken

product_zahnspülung = Produkt(name, float(price), int(quantity))
total_price = product_zahnspülung.total_price()

print(product_zahnspülung)

d = {"a": 3}
print(d)  # hier wird die String-Repräsentation

# Entpacken
# a, b, c = [1, 2, 3]

# OHNE Entpacken, oldschool
# result = [1, 2, 3]

# a = result[0]
# b = result[1]
# c = result[2]

# a: int = "1"
# b = "3"
# c: int = a + b
# print(c)
