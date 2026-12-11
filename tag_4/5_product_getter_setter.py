"""
Getter und Setter in Python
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
        self._name = name
        self.price = price
        self.quantity = quantity

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, _: str) -> None:
        """READ ONLY SETTER. wirft fehler, wenn versucht wird, namen zu ändern."""
        raise NotImplementedError("Name ist nicht veränderbar")

    @property
    def total(self) -> float:
        return self.price * self.quantity

    @property
    def price(self) -> float:
        """Getter von price"""
        return self._price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price < 0:
            raise ValueError("Der Preis darf nicht negativ sein!")
        self._price = new_price

    def __str__(self) -> str:
        return f"{self.name} kostet {self.price}"


product_zahnspülung = Produkt("Zahnspülung", 2.12, 10)
product_zahnspülung.price = 10
print(product_zahnspülung.price)
print(product_zahnspülung.total)
