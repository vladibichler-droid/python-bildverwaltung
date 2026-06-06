import os
import shutil
from PIL import Image


def erstelle_export_ordner():
    if not os.path.exists("exports"):
        os.mkdir("exports")


def analysiere_bilder():
    such_ordner = ["bilder", "sortiert"]
    export_ordner = "exports"
    bericht_datei = "bericht.txt"

    bild_endungen = [".jpg", ".jpeg", ".png", ".heic", ".gif", ".webp"]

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
                    if datei.lower().endswith(tuple(bild_endungen)):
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

    bild_endungen = [".jpg", ".jpeg", ".png", ".heic", ".gif", ".webp"]

    print()
    print("=========================")
    print("Bilder sortieren")
    print("=========================")
    print()
    print("ACHTUNG:")
    print("Die Bilder werden aus dem Ordner 'bilder' entfernt")
    print("und nach 'sortiert' verschoben.")
    print()

    bestaetigung = input("Möchtest du wirklich verschieben? ja/nein: ")

    if bestaetigung.lower() != "ja":
        print()
        print("Abgebrochen. Es wurde nichts verschoben.")
        return

    erstelle_export_ordner()

    if not os.path.exists(bilder_ordner):
        print("Der Ordner 'bilder' wurde nicht gefunden.")
        return

    if not os.path.exists(sortier_ordner):
        os.mkdir(sortier_ordner)

    ausgabe = []
    ausgabe.append("Sortier-Bericht")
    ausgabe.append("===============")
    ausgabe.append("")
    ausgabe.append("VERSCHIEBEMODUS")
    ausgabe.append("")

    verschoben = 0

    for datei in os.listdir(bilder_ordner):
        datei_klein = datei.lower()

        if datei_klein.endswith(tuple(bild_endungen)):
            endung = os.path.splitext(datei_klein)[1]
            ordner_name = endung.replace(".", "").upper()

            ziel_ordner = os.path.join(sortier_ordner, ordner_name)

            if not os.path.exists(ziel_ordner):
                os.mkdir(ziel_ordner)

            quell_pfad = os.path.join(bilder_ordner, datei)
            ziel_pfad = os.path.join(ziel_ordner, datei)

            if os.path.exists(ziel_pfad):
                ausgabe.append(f"Übersprungen, Datei existiert bereits: {datei}")
            else:
                shutil.move(quell_pfad, ziel_pfad)
                ausgabe.append(f"{datei} -> {ziel_ordner}")
                verschoben += 1

    ausgabe.append("")
    ausgabe.append(f"Insgesamt verschoben: {verschoben}")

    bericht_pfad = os.path.join(export_ordner, bericht_datei)

    with open(bericht_pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(ausgabe))

    print()
    print("\n".join(ausgabe))
    print()
    print(f"Bericht wurde gespeichert unter: {bericht_pfad}")


def finder_ordner_auswaehlen():
    print()
    print("=========================")
    print("Finder-Ordner sortieren")
    print("=========================")
    print()
    print("Gib den Pfad zu einem Ordner ein.")
    print("Tipp: Du kannst einen Ordner aus dem Finder ins Terminal ziehen.")
    print()

    ordner_pfad = input("Ordnerpfad: ").strip()

    if ordner_pfad.startswith("'") and ordner_pfad.endswith("'"):
        ordner_pfad = ordner_pfad[1:-1]

    if ordner_pfad.startswith('"') and ordner_pfad.endswith('"'):
        ordner_pfad = ordner_pfad[1:-1]

    print()

    if not os.path.exists(ordner_pfad) or not os.path.isdir(ordner_pfad):
        print("Ordner wurde nicht gefunden ❌")
        print("Bitte prüfe den Pfad.")
        return

    print("Ordner gefunden ✅")
    print(f"Pfad: {ordner_pfad}")
    print()

    bild_endungen = (
        ".jpg",
        ".jpeg",
        ".png",
        ".heic",
        ".gif",
        ".webp"
    )

    bilder = []

    for datei in os.listdir(ordner_pfad):
        datei_klein = datei.lower()

        if datei_klein.endswith(bild_endungen):
            bilder.append(datei)

    if len(bilder) == 0:
        print("Keine Bilddateien gefunden.")
        return

    print(f"Gefundene Bilddateien: {len(bilder)}")
    print()
    print("ACHTUNG:")
    print("Die Bilder werden wirklich verschoben.")
    print("Es werden Unterordner wie PNG, JPEG, HEIC erstellt.")
    print()

    bestaetigung = input("Möchtest du wirklich sortieren? ja/nein: ")

    if bestaetigung.lower() != "ja":
        print()
        print("Abgebrochen. Es wurde nichts verschoben.")
        return

    verschoben = 0
    uebersprungen = 0

    for bild in bilder:
        endung = os.path.splitext(bild.lower())[1]
        ordner_name = endung.replace(".", "").upper()

        ziel_ordner = os.path.join(ordner_pfad, ordner_name)

        if not os.path.exists(ziel_ordner):
            os.mkdir(ziel_ordner)

        quell_pfad = os.path.join(ordner_pfad, bild)
        ziel_pfad = os.path.join(ziel_ordner, bild)

        if os.path.exists(ziel_pfad):
            print(f"Übersprungen, existiert bereits: {bild}")
            uebersprungen += 1
        else:
            shutil.move(quell_pfad, ziel_pfad)
            print(f"Verschoben: {bild} -> {ordner_name}")
            verschoben += 1

    print()
    print("Sortierung abgeschlossen ✅")
    print(f"Verschoben: {verschoben}")
    print(f"Übersprungen: {uebersprungen}")