"""
Erstelle eine Klasse Auto
Nutze Typehint und Docstring

Attribute: marke, modell, baujahr
Methode: alter_berechnen(), __str__()

"""

from datetime import datetime


class Auto:
    """
    Repräsentiert ein Auto.

    Attributes:
        marke (str): Marke des Autos.
        modell (str): Modell des Autos.
        baujahr (int): Baujahr des Autos.
    """

    def __init__(self, marke: str, modell: str, baujahr: int) -> None:
        """
        Initialisiert ein Auto.

        Args:
            marke (str): Marke des Autos.
            modell (str): Modell des Autos.
            baujahr (int): Baujahr des Autos.
        """
        self.marke: str = marke
        self.modell: str = modell
        self.baujahr: int = baujahr

    def alter_berechnen(self) -> int:
        """
        Berechnet das Alter des Autos.

        Returns:
            int: Alter des Autos in Jahren.
        """
        aktuelles_jahr: int = datetime.now().year
        return aktuelles_jahr - self.baujahr

    def __str__(self) -> str:
        """
        Gibt eine lesbare Beschreibung des Autos zurück.

        Returns:
            str: Beschreibung des Autos.
        """
        return (
            f"{self.marke} {self.modell}, "
            f"Baujahr {self.baujahr}, "
            f"Alter: {self.alter_berechnen()} Jahre"
        )
