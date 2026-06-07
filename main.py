from funktionen.automatik import (
    automatikmodus,
)

from funktionen.bild_analyse import (
    analysiere_bilder,
)

from funktionen.sortierung import (
    sortiere_bilder_verschieben,
    sortiere_bilder_nach_aufnahmedatum,
)

from funktionen.duplikate import (
    duplikate_finden,
)

from funktionen.jahresordner import (
    finder_ordner_auswaehlen,
)


def projektinformationen():
    print()
    print("=========================")
    print("Projektinformationen")
    print("=========================")
    print()
    print("Projekt: Python Bildverwaltung")
    print("Version: 29")
    print()


def bericht_anzeigen():
    bericht_pfad = "exports/bericht.txt"

    print()
    print("=========================")
    print("Analysebericht")
    print("=========================")
    print()

    try:
        with open(bericht_pfad, "r", encoding="utf-8") as datei:
            print(datei.read())
    except FileNotFoundError:
        print("Es wurde noch kein Bericht gefunden.")


def menue():
    while True:
        print()
        print("=========================")
        print("Python Bildverwaltung")
        print("=========================")
        print()
        print("1 - Bildanalyse starten")
        print("2 - Projektinformationen")
        print("3 - Analysebericht anzeigen")
        print("4 - Bilder nach Dateityp sortieren")
        print("5 - Jahresordner erstellen")
        print("6 - Duplikate suchen")
        print("7 - Bilder nach Aufnahmedatum sortieren")
        print("8 - Automatikmodus")
        print("9 - Programm beenden")
        print()

        auswahl = input("Auswahl: ")

        if auswahl == "1":
            analysiere_bilder()

        elif auswahl == "2":
            projektinformationen()

        elif auswahl == "3":
            bericht_anzeigen()

        elif auswahl == "4":
            sortiere_bilder_verschieben()

        elif auswahl == "5":
            finder_ordner_auswaehlen()

        elif auswahl == "6":
            duplikate_finden()

        elif auswahl == "7":
            sortiere_bilder_nach_aufnahmedatum()

        elif auswahl == "8":
            automatikmodus()

        elif auswahl == "9":
            print()
            print("Programm beendet.")
            break

        else:
            print()
            print("Ungültige Eingabe.")

        input("\nDrücke Enter, um zum Menü zurückzukehren...")


menue()