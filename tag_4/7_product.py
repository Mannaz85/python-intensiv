class BaseProduct:
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, name) -> None:
        if len(name) < 3:
            raise ValueError("Name zu kurz")
        self._name = name

    def total(self):
        print("berechne total")


class FoodProduct(BaseProduct):
    def __init__(self, name: str, expiration_date: str):
        super().__init__(name)
        self.expiration_date = expiration_date

    def total(self):
        print("berechne total für foodprodukut")

    def __add__(self, other: object) -> FoodProduct:
        """Addiere zwei Foodproducts zu einem neuen Foodprodukt.
        OperatorOverloading."""
        if isinstance(other, FoodProduct):
            new_name = other.name + self.name
            return FoodProduct(new_name, "12.12.2092")

        raise TypeError("Diese Operation ist nicht implementiert.")


burger = FoodProduct(name="Hamburger", expiration_date="23.2.2024")
icecream = FoodProduct(name="Eisbecher", expiration_date="23.2.2024")
print(burger.name, burger.expiration_date)
burger.name = "Superburger"

new_food = burger + icecream
print(type(new_food), new_food.name)

# Operator Overloading
from pathlib import Path

path = Path(__file__)
path = path / "home/user"
