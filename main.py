from funktionen.bild_analyse import analysiere_bilder


def projektinformationen():
    print()
    print("=========================")
    print("Projektinformationen")
    print("=========================")
    print()
    print("Projekt: Python Bildverwaltung")
    print("Version: 20D")
    print()
    print("Vorhandene Funktionen:")
    print("- Bilder erkennen")
    print("- Dateitypen auswerten")
    print("- Bildgrößen anzeigen")
    print("- Größtes Bild finden")
    print("- Kleinstes Bild finden")
    print("- Bilder nach Größe sortieren")
    print("- Analysebericht exportieren")
    print("- Ordner automatisch erstellen")
    print("- Bilder kopieren")
    print("- Bilder verschieben")
    print("- Duplikate erkennen")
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
            inhalt = datei.read()

        print(inhalt)

    except FileNotFoundError:
        print("Es wurde noch kein Bericht gefunden.")
        print("Starte zuerst die Bildanalyse.")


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
        print("4 - Programm beenden")
        print()

        auswahl = input("Auswahl: ")

        if auswahl == "1":
            print()
            analysiere_bilder()
            print()
            input("Drücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "2":
            projektinformationen()
            input("Drücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "3":
            bericht_anzeigen()
            input("Drücke Enter, um zum Menü zurückzukehren...")

        elif auswahl == "4":
            print()
            print("Programm beendet.")
            break

        else:
            print()
            print("Ungültige Eingabe.")
            input("Drücke Enter, um zum Menü zurückzukehren...")


menue()