from funktionen.bild_analyse import (
    analysiere_bilder,
    sortiere_bilder_verschieben,
    finder_ordner_auswaehlen,
)

from funktionen.duplikate import (
    duplikate_finden,
)


def projektinformationen():
    print()
    print("=========================")
    print("Projektinformationen")
    print("=========================")
    print()
    print("Projekt: Python Bildverwaltung")
    print("Version: 22B")
    print()
    print("Vorhandene Funktionen:")
    print("- Bildanalyse")
    print("- Analysebericht anzeigen")
    print("- Bilder nach Dateityp verschieben")
    print("- Finder-Ordner auswählen")
    print("- Duplikate suchen")
    print("- Jahresordner erstellen")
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
        print("4 - Bilder sortieren")
        print("5 - Finder-Ordner auswählen")
        print("6 - Duplikate suchen")
        print("7 - Programm beenden")
        print()

        auswahl = input("Auswahl: ")

        if auswahl == "1":
            analysiere_bilder()
            input("\nDrücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "2":
            projektinformationen()
            input("Drücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "3":
            bericht_anzeigen()
            input("Drücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "4":
            sortiere_bilder_verschieben()
            input("\nDrücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "5":
            finder_ordner_auswaehlen()
            input("\nDrücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "6":
            duplikate_finden()
            input("\nDrücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "7":
            print()
            print("Programm beendet.")
            break

        else:
            print()
            print("Ungültige Eingabe.")
            input("Drücke Enter, um zum Menü zurückzukehren...")


menue()