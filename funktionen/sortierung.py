import os
import shutil

from funktionen.helper import (
    BILD_ENDUNGEN,
    erstelle_export_ordner,
)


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