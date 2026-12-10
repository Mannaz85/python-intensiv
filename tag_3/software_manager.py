"""Funktionen zum Managen von Software Produkten."""

MAX_PRODUCTS = 3


def list_software(software_liste: list) -> None:
    """Listet bestehende Software auf."""

    for product in software_liste[0:MAX_PRODUCTS]:
        print("=>", product)

    print(locals())


def add_software(software_liste: list, name: str) -> None:
    """Füge eine neue Software in die Software-Verwaltung.
    Hier tritt ein Seiteneffekt auf: die globale Liste software
    wird verändert.
    """
    print(f"ID von software: {id(software_liste)}")
    software_liste.insert(0, name)


def delete_software(software_liste: list, name: str) -> None:
    """Lösche ein Produkt aus der Liste (remove)"""
    software_liste.remove(name)
