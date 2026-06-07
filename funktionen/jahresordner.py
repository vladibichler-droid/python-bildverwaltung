import os
import datetime

from funktionen.helper import (
    BILD_ENDUNGEN,
    STANDARD_BILDER_ORDNER,
    bereinige_ordnerpfad,
)


def finder_ordner_auswaehlen():
    print()
    print("=========================")
    print("Jahresordner erstellen")
    print("=========================")
    print()

    print(f"Standardordner: {STANDARD_BILDER_ORDNER}")
    print("Enter drücken = Standardordner verwenden")
    print()

    ordner_pfad = input("Ordnerpfad: ")
    ordner_pfad = bereinige_ordnerpfad(ordner_pfad)

    if not os.path.exists(ordner_pfad) or not os.path.isdir(ordner_pfad):
        print("Ordner wurde nicht gefunden ❌")
        return

    jahre = {}

    for aktueller_ordner, unterordner, dateien in os.walk(ordner_pfad):
        for datei in dateien:
            if not datei.lower().endswith(BILD_ENDUNGEN):
                continue

            pfad = os.path.join(aktueller_ordner, datei)
            zeitstempel = os.path.getmtime(pfad)
            jahr = str(datetime.datetime.fromtimestamp(zeitstempel).year)

            if jahr in jahre:
                jahre[jahr] += 1
            else:
                jahre[jahr] = 1

    print()
    print("Vorschau der Jahresordner:")
    print()

    for jahr, anzahl in sorted(jahre.items()):
        print(f"{jahr}")
        print(f"└── {anzahl} Bilder")

    print()

    bestaetigung = input("Jahresordner wirklich erstellen? ja/nein: ")

    if bestaetigung.lower() != "ja":
        return

    for jahr in sorted(jahre.keys()):
        jahresordner = os.path.join(ordner_pfad, jahr)

        if not os.path.exists(jahresordner):
            os.mkdir(jahresordner)

    print()
    print("Jahresordner-Erstellung abgeschlossen ✅")