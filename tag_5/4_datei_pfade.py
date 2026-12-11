r"""
Dateipfade in Python
C:/Users/admin/python_kurs/datei.txt

Akutelle Arbeitsverzeichnis: der Ort, an dem das Python-Programm
aufgerufen wird

Wenn ich in C:\Users\Teilnehmer\python_kurs\ stehe und das Programm
tag_5/4_datei_pfade.py

PS C:\Users\bernd\python_kurs\  python tag_5/4_datei_pfade.py
=> Akutelle Arbeitsverzeichnis: C:\Users\Teilnehmer\python_kurs
"""

from pathlib import Path

# Absoluter Pfad zum aktuellen Verzeichnis, in dem die Python Datei liegt
BASE_DIR = Path(__file__).parent.parent / "data"
print("Pfad zu tag_5:", BASE_DIR)

print("Akutelle Arbeitsverzeichnis:", Path.cwd())

# mit r-String kann man absolute Pfade unter Windows angeben
# hier hardkodiert (unter Umständen problematisch, da die Datei nicht
# auf jedem Rechner vorhanden ist)
pfad = r"C:\Users\Teilnehmer\python_kurs\tag_5\food.txt"

try:
    f = open(BASE_DIR / "food.txt", mode="r", encoding="utf-8")
    content = f.read()
    print(content)
    f.close()
except Exception as e:
    print("Konnte nicht geöffnet werden.", str(e))
