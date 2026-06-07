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
    duplikate_verschoben = duplikate_finden(automatisch=True)

    print()
    print("=== Schritt 2 ===")
    sortier_ergebnis = sortiere_bilder_nach_aufnahmedatum(
        automatisch=True
    )

    bilder_verarbeitet = sortier_ergebnis["verarbeitet"]
    mit_aufnahmedatum = sortier_ergebnis["mit_aufnahmedatum"]
    ohne_aufnahmedatum = sortier_ergebnis["ohne_aufnahmedatum"]

    print()
    print("=========================")
    print("Abschlussbericht")
    print("=========================")
    print()
    print(f"Duplikate verschoben: {duplikate_verschoben}")
    print(f"Bilder verarbeitet: {bilder_verarbeitet}")
    print(f"Mit Aufnahmedatum: {mit_aufnahmedatum}")
    print(f"Ohne Aufnahmedatum: {ohne_aufnahmedatum}")
    print()
    print("Automatikmodus abgeschlossen ✅")