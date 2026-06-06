import os
from PIL import Image


def analysiere_bilder():
    such_ordner = ["bilder", "sortiert"]

    export_ordner = "exports"
    bericht_datei = "bericht.txt"

    bild_endungen = [".jpg", ".jpeg", ".png", ".heic", ".gif", ".webp"]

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
                    datei_klein = datei.lower()

                    if datei_klein.endswith(tuple(bild_endungen)):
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
    print("")
    print(f"Bericht wurde gespeichert unter: {bericht_pfad}")