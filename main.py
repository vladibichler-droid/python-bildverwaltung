from funktionen.bild_analyse import analysiere_bilder


def projektinformationen():
    print()
    print("=========================")
    print("Projektinformationen")
    print("=========================")
    print()
    print("Projekt: Python Bildverwaltung")
    print("Version: 20C")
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


def menue():
    while True:
        print()
        print("=========================")
        print("Python Bildverwaltung")
        print("=========================")
        print()
        print("1 - Bildanalyse starten")
        print("2 - Projektinformationen")
        print("3 - Programm beenden")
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
            print()
            print("Programm beendet.")
            break

        else:
            print()
            print("Ungültige Eingabe.")
            input("Drücke Enter, um zum Menü zurückzukehren...")


menue()