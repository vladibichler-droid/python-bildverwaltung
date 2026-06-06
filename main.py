from funktionen.bild_analyse import analysiere_bilder


def menue():
    while True:
        print()
        print("=========================")
        print("Python Bildverwaltung")
        print("=========================")
        print()
        print("1 - Bildanalyse starten")
        print("2 - Programm beenden")
        print()

        auswahl = input("Auswahl: ")

        if auswahl == "1":
            print()
            analysiere_bilder()

        elif auswahl == "2":
            print()
            print("Programm beendet.")
            break

        else:
            print()
            print("Ungültige Eingabe.")


menue()