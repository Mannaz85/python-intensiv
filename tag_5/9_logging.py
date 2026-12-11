"""
Das Python logging Module: Loggen um Fehlermeldungen / Debuggen

Jedes Modul (aka Python-Datei) kann einen logger definieren
Jeder Logger hat einen oder mehrere Handler (FileHandler, StreamHandler, EmailHandler)
Jeder Handler hat einen Formatter

DEBUG
INFO
WARNING
ERROR
CRITICAL
"""

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Auf die Konsole loggen wir alles ab INFO
stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)

# wir loggen nur ERROR ins File
file_handler = logging.FileHandler("debug.log")
file_handler.setLevel(logging.ERROR)

formatter = logging.Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s")
file_handler.setFormatter(formatter)

logger.addHandler(stream_handler)
logger.addHandler(file_handler)


def load_data():
    """Simuliert eine etwas komplexere Funktion mit remote Zugriff."""
    logger.debug("Daten wurden geladen")
    logger.error("Problem aufgetreten")


if __name__ == "__main__":
    # Wird nur ausgeführt, wenn das Programm direkt ausgeführt wird
    load_data()
