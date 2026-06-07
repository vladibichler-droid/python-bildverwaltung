import os
import shutil
import hashlib
import datetime

from PIL import Image

from funktionen.helper import (
    BILD_ENDUNGEN,
    erstelle_export_ordner,
    bereinige_ordnerpfad,
)


def analysiere_bilder():
    such_ordner = ["bilder", "sortiert"]
    export_ordner = "exports"
    bericht_datei = "bericht.txt"

    erstelle_export_ordner()

    ausgabe = []
    ausgabe.append("Bildanalyse-Bericht")
    ausgabe.append("===================")
    ausgabe.append("")
    ausgabe.append("BILDAUFLÖSUNG")
    ausgabe.append("")

    bild_pfade = []

    for basis_ordner in such_ordner:
        if os.path.exists(basis_ordner):
            for aktueller_ordner, unterordner, dateien in os.walk(basis_ordner):
                for datei in dateien:
                    if datei.lower().endswith(tuple(BILD_ENDUNGEN)):
                        pfad = os.path.join(aktueller_ordner, datei)
                        bild_pfade.append(pfad)

    for pfad in bild_pfade:
        try:
            with Image.open(pfad) as bild:
                breite, hoehe = bild.size

            ausgabe.append(f"Datei: {pfad}")
            ausgabe.append(f"Auflösung: {breite} x {hoehe} Pixel")
            ausgabe.append("")

        except Exception:
            ausgabe.append(f"Datei: {pfad}")
            ausgabe.append("Auflösung konnte nicht gelesen werden.")
            ausgabe.append("")

    ausgabe.append(f"Geprüfte Bilddateien: {len(bild_pfade)}")

    bericht_pfad = os.path.join(export_ordner, bericht_datei)

    with open(bericht_pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(ausgabe))

    print("\n".join(ausgabe))
    print()
    print(f"Bericht wurde gespeichert unter: {bericht_pfad}")


def sortiere_bilder_verschieben():
    bilder_ordner = "bilder"
    sortier_ordner = "sortiert"
    export_ordner = "exports"
    bericht_datei = "bericht.txt"

    print()
    print("=========================")
    print("Bilder sortieren")
    print("=========================")
    print()

    bestaetigung = input("Möchtest du wirklich verschieben? ja/nein: ")

    if bestaetigung.lower() != "ja":
        return

    erstelle_export_ordner()

    if not os.path.exists(bilder_ordner):
        return

    if not os.path.exists(sortier_ordner):
        os.mkdir(sortier_ordner)

    ausgabe = []
    verschoben = 0

    for datei in os.listdir(bilder_ordner):
        datei_klein = datei.lower()

        if datei_klein.endswith(tuple(BILD_ENDUNGEN)):
            endung = os.path.splitext(datei_klein)[1]
            ordner_name = endung.replace(".", "").upper()

            ziel_ordner = os.path.join(sortier_ordner, ordner_name)

            if not os.path.exists(ziel_ordner):
                os.mkdir(ziel_ordner)

            quell_pfad = os.path.join(bilder_ordner, datei)
            ziel_pfad = os.path.join(ziel_ordner, datei)

            if not os.path.exists(ziel_pfad):
                shutil.move(quell_pfad, ziel_pfad)
                verschoben += 1

    ausgabe.append(f"Insgesamt verschoben: {verschoben}")

    bericht_pfad = os.path.join(export_ordner, bericht_datei)

    with open(bericht_pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(ausgabe))


def finder_ordner_auswaehlen():
    print()
    print("=========================")
    print("Jahresordner erstellen")
    print("=========================")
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

    print("Jahresordner-Erstellung abgeschlossen ✅")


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