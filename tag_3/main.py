"""
Firmen Software-Verwaltung
Jedes Programm besteht aus 2 Teilen: Daten und Verhalten

global: Alle Variablen außerhalb von Funktionen (und Klassen)
lokal: Variablen bekannt innerhalb von Funktionen
"""

from software_manager import list_software

# import random
# import sys
# from random import randint
# import random

# random.randint
# print(randint(2, 45))
# for key in sys.modules:
#     print(key)

# print(sys.modules["random"].randrange(3, 7))


def main():
    # Der Einstiegspunkt in ein Programm ist die main-Funktion
    software = ["Excel", "Photoshop", "Word"]

    list_software(software)
    # software_manager.add_software(software, "Citrix")
    # software_manager.delete_software(software, name="Citrix")
    # software_manager.list_software(software)


#
if __name__ == "__main__":
    main()

# python main.py
