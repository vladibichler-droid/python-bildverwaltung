from funktionen.duplikate import duplikate_finden
from funktionen.sortierung import sortiere_bilder_nach_aufnahmedatum


def automatikmodus():
    print()
    print("=========================")
    print("Automatikmodus")
    print("=========================")
    print()
    print("Folgende Schritte werden ausgeführt:")
    print("1. Duplikate suchen und verschieben")
    print("2. Bilder nach Aufnahmedatum sortieren")
    print()

    bestaetigung = input("Automatikmodus starten? ja/nein: ")

    if bestaetigung.lower() != "ja":
        print("Abgebrochen.")
        return

    print()
    print("=== Schritt 1 ===")
    duplikate_finden()

    print()
    print("=== Schritt 2 ===")
    sortiere_bilder_nach_aufnahmedatum()

    print()
    print("Automatikmodus abgeschlossen ✅")