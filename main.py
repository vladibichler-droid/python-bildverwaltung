from funktionen.bild_analyse import analysiere_bilder, sortiere_bilder_verschieben


def projektinformationen():
    print()
    print("=========================")
    print("Projektinformationen")
    print("=========================")
    print()
    print("Projekt: Python Bildverwaltung")
    print("Version: 20E")
    print()
    print("Vorhandene Funktionen:")
    print("- Bildanalyse")
    print("- Analysebericht anzeigen")
    print("- Bilder nach Dateityp verschieben")
    print("- Bildauflösung anzeigen")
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
        print("5 - Programm beenden")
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
            print()
            print("Programm beendet.")
            break

        else:
            print()
            print("Ungültige Eingabe.")
            input("Drücke Enter, um zum Menü zurückzukehren...")


menue()