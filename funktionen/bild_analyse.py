import os
import shutil


def analysiere_bilder():
    bilder_ordner = "bilder"
    export_ordner = "exports"
    bericht_datei = "bericht.txt"
    sortier_ordner = "sortiert"

    bild_endungen = [".jpg", ".jpeg", ".png", ".heic", ".gif", ".webp"]

    print("VERSCHIEBEMODUS")
    print("Achtung: Bilder werden aus dem Ordner 'bilder' entfernt")
    print("und in den Ordner 'sortiert' verschoben.")
    print()

    bestaetigung = input("Möchtest du wirklich verschieben? ja/nein: ")

    if bestaetigung.lower() != "ja":
        print("Abgebrochen. Es wurde nichts verschoben.")
        return

    dateien = os.listdir(bilder_ordner)

    bilder = []
    dateitypen = {}

    for datei in dateien:
        datei_klein = datei.lower()

        if datei_klein.endswith(tuple(bild_endungen)):
            bilder.append(datei)

            endung = os.path.splitext(datei_klein)[1]

            if endung in dateitypen:
                dateitypen[endung] += 1
            else:
                dateitypen[endung] = 1

    if not os.path.exists(sortier_ordner):
        os.mkdir(sortier_ordner)

    for endung in dateitypen:
        ordner_name = endung.replace(".", "").upper()
        ordner_pfad = os.path.join(sortier_ordner, ordner_name)

        if not os.path.exists(ordner_pfad):
            os.mkdir(ordner_pfad)

    ausgabe = []

    ausgabe.append("Bildanalyse-Bericht")
    ausgabe.append("===================")
    ausgabe.append("")
    ausgabe.append("VERSCHIEBEMODUS")
    ausgabe.append("Die Bilder wurden verschoben.")
    ausgabe.append("")

    ausgabe.append("Verschobene Bilder:")
    ausgabe.append("")

    for bild in bilder:
        endung = os.path.splitext(bild.lower())[1]
        ordner_name = endung.replace(".", "").upper()

        ziel_ordner = os.path.join(sortier_ordner, ordner_name)

        quell_pfad = os.path.join(bilder_ordner, bild)
        ziel_pfad = os.path.join(ziel_ordner, bild)

        shutil.move(quell_pfad, ziel_pfad)

        ausgabe.append(f"{bild} -> {ziel_ordner}")

    ausgabe.append("")
    ausgabe.append(f"Insgesamt verschoben: {len(bilder)} Bilddateien")

    bericht_pfad = os.path.join(export_ordner, bericht_datei)

    with open(bericht_pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(ausgabe))

    print()
    print("\n".join(ausgabe))
    print()
    print(f"Bericht wurde gespeichert unter: {bericht_pfad}")