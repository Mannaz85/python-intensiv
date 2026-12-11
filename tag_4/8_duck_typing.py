from typing import Protocol


class HasTotalPrice(Protocol):
    """Protokoll legt fest, welche Eigenschaften und Methoden ein Objekt haben muss."""

    def total_price(self) -> int: ...


class HasName(Protocol):
    def set_name(self): ...


class ProductProtocol(HasTotalPrice, HasName, Protocol):
    """verbindet zwei Protokolle"""

    pass


class Produkt:
    def total_price(self):
        return 42

    def set_name(self):
        pass


class Insurance:
    def total_price(self):
        return 142

    def set_name(self):
        pass


def print_prices(products: list[ProductProtocol]):
    for product in products:
        print(product.total_price(), product.set_name())


print_prices([Produkt(), Insurance()])
