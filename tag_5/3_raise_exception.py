"""
Eine Exception erheben, wenn eine Aufgabe nicht erfüllt werden kann
zb. Berechnung von negativer Fläche oder Überweisen von negativem Betrag
im Beispiel nutzen wir für letzeres eine eigene Exception.
"""


class MoneyTransferError(Exception):
    pass


def area(a: float, b: float) -> float:
    """Berechne Rechteck Fläche von a und b."""
    if a < 0 or b < 0:
        raise ValueError("die Seitenlängen a und b dürfen nicht negativ sein.")
    return a * b


def money_transfer(betrag: int) -> None:
    """Transferiere Geld an eine andere Stelle."""
    if betrag < 0:
        raise MoneyTransferError("Negative Beträge können nicht überwiesen werden.")

    # hier folgt der MoneyTransfer
    print(f"Betrag {betrag} wurde überwiesen")


area(1, 2)
try:
    money_transfer(-100)
except MoneyTransferError as e:
    print(e)
    print("User nochmal nach Betrag fragen")
except ValueError as e:
    print(e)
