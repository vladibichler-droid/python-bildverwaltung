import os
import shutil
import hashlib

from funktionen.helper import (
    BILD_ENDUNGEN,
    STANDARD_BILDER_ORDNER,
    bereinige_ordnerpfad,
)


def duplikate_finden(automatisch=False):
    print()
    print("=========================")
    print("Duplikate suchen")
    print("=========================")
    print()

    if automatisch:
        ordner_pfad = STANDARD_BILDER_ORDNER
    else:
        print(f"Standardordner: {STANDARD_BILDER_ORDNER}")
        print("Enter drücken = Standardordner verwenden")
        print()

        ordner_pfad = input("Ordnerpfad: ")
        ordner_pfad = bereinige_ordnerpfad(ordner_pfad)

    if not os.path.exists(ordner_pfad) or not os.path.isdir(ordner_pfad):
        print("Ordner wurde nicht gefunden ❌")
        return 0

    hashes = {}
    duplikate = []

    for aktueller_ordner, unterordner, dateien in os.walk(ordner_pfad):
        for datei in dateien:
            if not datei.lower().endswith(BILD_ENDUNGEN):
                continue

            pfad = os.path.join(aktueller_ordner, datei)

            with open(pfad, "rb") as bilddatei:
                datei_hash = hashlib.md5(
                    bilddatei.read()
                ).hexdigest()

            if datei_hash in hashes:
                duplikate.append((hashes[datei_hash], pfad))
            else:
                hashes[datei_hash] = pfad

    if len(duplikate) == 0:
        print()
        print("Keine Duplikate gefunden ✅")
        return 0

    print()
    print(f"Gefundene Duplikate: {len(duplikate)}")
    print()

    for original, kopie in duplikate:
        print(f"Original: {original}")
        print(f"Kopie:    {kopie}")
        print()

    if automatisch:
        bestaetigung = "ja"
    else:
        print("ACHTUNG:")
        print("Die Duplikate werden verschoben.")
        print("Die Originale bleiben erhalten.")
        print()

        bestaetigung = input(
            "Duplikate in Ordner 'duplikate' verschieben? ja/nein: "
        )

    if bestaetigung.lower() != "ja":
        print("Abgebrochen.")
        return 0

    duplikate_ordner = os.path.join(
        ordner_pfad,
        "duplikate"
    )

    if not os.path.exists(duplikate_ordner):
        os.mkdir(duplikate_ordner)

    verschoben = 0

    for original, kopie in duplikate:
        dateiname = os.path.basename(kopie)

        ziel_pfad = os.path.join(
            duplikate_ordner,
            dateiname
        )

        if os.path.exists(ziel_pfad):
            name, endung = os.path.splitext(dateiname)

            nummer = 1

            while True:
                neuer_name = f"{name}_{nummer}{endung}"
                neuer_pfad = os.path.join(
                    duplikate_ordner,
                    neuer_name
                )

                if not os.path.exists(neuer_pfad):
                    ziel_pfad = neuer_pfad
                    break

                nummer += 1

        shutil.move(kopie, ziel_pfad)

        print(f"Verschoben: {dateiname}")

        verschoben += 1

    print()
    print("Duplikat-Bereinigung abgeschlossen ✅")
    print(f"Verschobene Duplikate: {verschoben}")
    print(f"Zielordner: {duplikate_ordner}")

    return verschoben