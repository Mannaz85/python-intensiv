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

    def __str__(self) -> str:
        """Öffentliche Repräsentation für den End-Nutzer."""
        return f"{self.name} => {self.price}"

    def __repr__(self) -> str:
        """Interne Repräsentation, z.B. für Debugging.
        Produkt('Zahnpasta', 2.23, 10)
        """
        return (
            f"{self.__class__.__name__}({self.name!r}, {self.price}, {self.quantity})"
        )


def create_product_list(csv_liste: list[str]) -> list[Produkt]:
    """Erzeuge Liste von Produkt-Objekt aus CSV-Liste."""
    product_list = []
    for csv_string in csv_liste:
        name, price, quantity = csv_string.split(",")
        p = Produkt(name, float(price), int(quantity))
        product_list.append(p)

    return product_list


# Aufgabe: wir wollen aus einer CSV-Liste eine Liste mit Produkt-Objekten machen
# Hintergrund (später) z.B. normalisierung, Validierung, Berechnungen, Ausgaben
products_csv = [
    "Zahnspülung Aldi,23.2,40",
    "Zahnpasta Lidl,3.32,20",
    "Zahnbürste DM,2.0,10",
]

products = create_product_list(products_csv)
print(products)
# for product in products:
#     print(product)
