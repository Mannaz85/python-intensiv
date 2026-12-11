"""
@classmethod: eine Methode, die Zugriff auf die Klasse und nicht das Objekt hat
"""


class Produkt:
    """
    Repräsentiert ein Produkt.

    Args:
        name (str): Name des Produkts.
        price (float): Preis des Produkts.
        quantity (int): Menge des Produkts.
    """

    # Klassenvariable (statisch)
    counter = 0

    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name
        self.price = price
        self.quantity = quantity
        Produkt.counter += 1

    def total_price(self) -> float:
        """Berechnet den Gesamtpreis aus price und quantity."""
        return self.price * self.quantity

    @classmethod
    def from_csv(cls, csv: str) -> Produkt:
        name, price, quantity = csv.split(",")
        return cls(name, float(price), int(quantity))

    @staticmethod
    def euro_to_cents(euro: float) -> int:
        return int(euro * 100)


products_csv = [
    "Zahnspülung Aldi,23.2,40",
    "Zahnpasta Lidl,3.32,20",
    "Zahnbürste DM,2.0,10",
]
for csv in products_csv:
    p = Produkt.from_csv(csv)
    cents = Produkt.euro_to_cents(p.price)
    print("Bisher erstellte Produkte:", Produkt.counter)
