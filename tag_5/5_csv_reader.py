"""
Die Datei volcanos.csv einlesen und verarbeiten

222030,"Barrier, The",Kenya,Africa and Red Sea,Africa (eastern),2.320000000000000,36.570000000000000,2,1,2,1,NULL,1
"""

import csv
from pathlib import Path

# CSV Datei liegt im aktuellen Verzeichnis
BASE_DIR = Path(__file__).parent


def read_csv(filepath: str):
    """Lese Volcanos CSV Datei ein."""

    with open(BASE_DIR / filepath, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=",")
        for row in reader:
            if row["Country"] == "France":
                print(row)


# der Kontext-Manager with open kümmert sich darum, dass die Datei
# in JEDEM Fall wieder geschlossen wird.
read_csv("volcanos.csv")
