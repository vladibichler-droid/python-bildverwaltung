import os
import hashlib

from funktionen.helper import (
    BILD_ENDUNGEN,
    bereinige_ordnerpfad,
)


def duplikate_finden():
    print()
    print("=========================")
    print("Duplikate suchen")
    print("=========================")
    print()

    ordner_pfad = input("Ordnerpfad: ")
    ordner_pfad = bereinige_ordnerpfad(ordner_pfad)

    if not os.path.exists(ordner_pfad) or not os.path.isdir(ordner_pfad):
        print("Ordner wurde nicht gefunden ❌")
        return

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
        print("Keine Duplikate gefunden ✅")
        return

    print()

    for original, kopie in duplikate:
        print(f"Original: {original}")
        print(f"Kopie:    {kopie}")
        print()

    print(f"Insgesamt gefundene Duplikate: {len(duplikate)}")