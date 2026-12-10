"""
Modul Docstring
Funktionen dokumentieren

1. Zeile ist die Summary Line
2 und weitere Zeilen sind die weitere Beschreibung der Funktion
mit Args lassen sich die Argumente beschreiben.
"""


def rauminhalt(a, b, c):
    """Berechne Rauminhalt von a, b, c."""
    return a * b * c


def sync_database(db_name, force):
    """Halte Database in sync. Wenn force=True, überschreibe Daten.

    Args:
        db_name: Die Datenbank, die gesynct werden soll
        force: Erzwinge das Überschreiben der Daten

    Return:
        Ergebnis der Synchronisation
    """
