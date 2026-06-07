import os
import shutil

from PIL import Image

from funktionen.helper import (
    BILD_ENDUNGEN,
    STANDARD_BILDER_ORDNER,
    erstelle_export_ordner,
    bereinige_ordnerpfad,
)


def sortiere_bilder_verschieben():
    bilder_ordner = "bilder"
    sortier_ordner = "sortiert"
    export_ordner = "exports"
    bericht_datei = "bericht.txt"

    print()
    print("=========================")
    print("Bilder nach Dateityp sortieren")
    print("=========================")
    print()

    bestaetigung = input("Möchtest du wirklich verschieben? ja/nein: ")

    if bestaetigung.lower() != "ja":
        print("Abgebrochen.")
        return

    erstelle_export_ordner()

    if not os.path.exists(bilder_ordner):
        print("Der Ordner 'bilder' wurde nicht gefunden.")
        return

    if not os.path.exists(sortier_ordner):
        os.mkdir(sortier_ordner)

    ausgabe = []
    verschoben = 0
    uebersprungen = 0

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

            if os.path.exists(ziel_pfad):
                ausgabe.append(f"Übersprungen: {datei}")
                uebersprungen += 1
            else:
                shutil.move(quell_pfad, ziel_pfad)
                ausgabe.append(f"{datei} -> {ziel_ordner}")
                verschoben += 1

    ausgabe.append("")
    ausgabe.append(f"Insgesamt verschoben: {verschoben}")
    ausgabe.append(f"Übersprungen: {uebersprungen}")

    bericht_pfad = os.path.join(export_ordner, bericht_datei)

    with open(bericht_pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(ausgabe))

    print()
    print("\n".join(ausgabe))
    print()
    print(f"Bericht wurde gespeichert unter: {bericht_pfad}")


def lese_aufnahmedatum(bild_pfad):
    try:
        with Image.open(bild_pfad) as bild:
            exif_daten = bild.getexif()

        aufnahmedatum = exif_daten.get(36867)

        if aufnahmedatum is None:
            aufnahmedatum = exif_daten.get(306)

        if aufnahmedatum is None:
            return None

        jahr = aufnahmedatum[0:4]
        monat = aufnahmedatum[5:7]

        return jahr, monat

    except Exception:
        return None


def erstelle_eindeutigen_zielpfad(ziel_pfad):
    if not os.path.exists(ziel_pfad):
        return ziel_pfad

    ordner = os.path.dirname(ziel_pfad)
    dateiname = os.path.basename(ziel_pfad)

    name, endung = os.path.splitext(dateiname)

    nummer = 1

    while True:
        neuer_name = f"{name}_{nummer}{endung}"
        neuer_pfad = os.path.join(ordner, neuer_name)

        if not os.path.exists(neuer_pfad):
            return neuer_pfad

        nummer += 1


def sortiere_bilder_nach_aufnahmedatum(automatisch=False):
    print()
    print("=========================")
    print("Bilder nach Aufnahmedatum sortieren")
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
        return {
            "verarbeitet": 0,
            "mit_aufnahmedatum": 0,
            "ohne_aufnahmedatum": 0,
        }

    ziel_basis_ordner = os.path.join(ordner_pfad, "nach_aufnahmedatum")

    bilder = []

    for aktueller_ordner, unterordner, dateien in os.walk(ordner_pfad):
        if aktueller_ordner.startswith(ziel_basis_ordner):
            continue

        for datei in dateien:
            if datei.lower().endswith(BILD_ENDUNGEN):
                bild_pfad = os.path.join(aktueller_ordner, datei)
                bilder.append(bild_pfad)

    if len(bilder) == 0:
        print("Keine Bilddateien gefunden.")
        return {
            "verarbeitet": 0,
            "mit_aufnahmedatum": 0,
            "ohne_aufnahmedatum": 0,
        }

    print()
    print(f"Gefundene Bilddateien: {len(bilder)}")
    print()
    print("ACHTUNG:")
    print("Die Bilder werden wirklich verschoben.")
    print("Zielstruktur:")
    print("nach_aufnahmedatum/Jahr/Monat")
    print()
    print("Bilder ohne Aufnahmedatum landen in:")
    print("nach_aufnahmedatum/UNBEKANNT")
    print()

    if automatisch:
        bestaetigung = "ja"
    else:
        bestaetigung = input("Wirklich nach Aufnahmedatum sortieren? ja/nein: ")

    if bestaetigung.lower() != "ja":
        print("Abgebrochen.")
        return {
            "verarbeitet": 0,
            "mit_aufnahmedatum": 0,
            "ohne_aufnahmedatum": 0,
        }

    if not os.path.exists(ziel_basis_ordner):
        os.mkdir(ziel_basis_ordner)

    verschoben = 0
    unbekannt = 0
    mit_aufnahmedatum = 0

    for bild_pfad in bilder:
        aufnahmedatum = lese_aufnahmedatum(bild_pfad)

        if aufnahmedatum is None:
            ziel_ordner = os.path.join(ziel_basis_ordner, "UNBEKANNT")
            unbekannt += 1
        else:
            jahr, monat = aufnahmedatum
            ziel_ordner = os.path.join(ziel_basis_ordner, jahr, monat)
            mit_aufnahmedatum += 1

        if not os.path.exists(ziel_ordner):
            os.makedirs(ziel_ordner)

        dateiname = os.path.basename(bild_pfad)
        ziel_pfad = os.path.join(ziel_ordner, dateiname)
        ziel_pfad = erstelle_eindeutigen_zielpfad(ziel_pfad)

        shutil.move(bild_pfad, ziel_pfad)
        verschoben += 1

        print(f"Verschoben: {dateiname} -> {ziel_ordner}")

    print()
    print("Sortierung nach Aufnahmedatum abgeschlossen ✅")
    print(f"Verschoben: {verschoben}")
    print(f"Ohne Aufnahmedatum: {unbekannt}")

    return {
        "verarbeitet": verschoben,
        "mit_aufnahmedatum": mit_aufnahmedatum,
        "ohne_aufnahmedatum": unbekannt,
    }