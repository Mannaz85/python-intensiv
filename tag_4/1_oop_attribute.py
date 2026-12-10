"""
Attribute eines Objekts

Ein Haus hat Fenster und Türen.
Ein Kurs hat einen Kursnamen und eine Agenda
"""


class House:
    def __init__(self, size: int, windows: int, bewohner: int = 3) -> None:
        self.size = size
        self.windows = windows
        self.bewohner = bewohner
        print(id(self))


lebkuchenhouse = House(size=3, windows=23)  # size=34, windows=3
print("Lebkuchen id:", id(lebkuchenhouse))
lebkuchenhouse.kamine = 2

minihouse = House(10, 2, 89)

minihouse.size = 42  # (set) setzen eines Attribut-Wertes

print(minihouse.size)  # (get) holen eines Attributwertes
print(lebkuchenhouse.size)
user_anzahl = int(input("Wieviele Personen sollen ins Lebkuchenhaus? "))
if user_anzahl > 0:
    lebkuchenhouse.bewohner = user_anzahl

print(f"Im lebkuchenhaus wohnen {lebkuchenhouse.bewohner} Bewohner")

for house in [lebkuchenhouse, minihouse]:
    if hasattr(house, "kamine"):
        print("Anzahl Kamine:", house.kamine)
