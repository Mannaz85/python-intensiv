"""
TypeHints: Hinweise für Datentypen
"""


def read_computer(computer: dict):
    """Lese das Computer-Dict aus."""
    print(computer.get("name"))  # computer["name"]


pc = {
    "name": "PC01",
    "os": "linux",
}
read_computer(pc)

# Problem: wir übergeben Liste und kein Dict
pc2 = ["PC02", "windows"]
# read_computer(pc2)


def calculate_total(price: float, quantity: int) -> float:
    """Berechne Gesamtpreis der Anzahl der Produkte."""
    return price * quantity


result = calculate_total(1.2, 3)
print(f"{result:.2f}")
