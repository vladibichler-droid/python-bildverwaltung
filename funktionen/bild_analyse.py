import os
import shutil


def analysiere_bilder():
    bilder_ordner = "bilder"
    export_ordner = "exports"
    bericht_datei = "bericht.txt"
    sortier_ordner = "sortiert"

    bild_endungen = [".jpg", ".jpeg", ".png", ".heic", ".gif", ".webp"]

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

    gesamtgroesse_mb = 0
    groesstes_bild = ""
    groesste_groesse_mb = 0
    kleinstes_bild = ""
    kleinste_groesse_mb = float("inf")
    bilder_mit_groesse = []

    ausgabe = []

    ausgabe.append("Bildanalyse-Bericht")
    ausgabe.append("===================")
    ausgabe.append("")

    ausgabe.append("KOPIERMODUS")
    ausgabe.append("Die Bilder werden kopiert.")
    ausgabe.append("Die Originale bleiben im Ordner 'bilder'.")
    ausgabe.append("")

    ausgabe.append("Automatisch erstellte Ordner:")
    ausgabe.append("")
    ausgabe.append(sortier_ordner)

    for endung in dateitypen:
        ordner_name = endung.replace(".", "").upper()
        ausgabe.append(f"{sortier_ordner}/{ordner_name}")

    ausgabe.append("")

    ausgabe.append("Kopierte Bilder:")
    ausgabe.append("")

    for bild in bilder:
        endung = os.path.splitext(bild.lower())[1]
        ordner_name = endung.replace(".", "").upper()

        ziel_ordner = os.path.join(sortier_ordner, ordner_name)

        quell_pfad = os.path.join(bilder_ordner, bild)
        ziel_pfad = os.path.join(ziel_ordner, bild)

        shutil.copy2(quell_pfad, ziel_pfad)

        ausgabe.append(f"{bild} -> {ziel_ordner}")

    ausgabe.append("")

    ausgabe.append("Dateitypen:")
    ausgabe.append("")

    for endung, anzahl in dateitypen.items():
        ausgabe.append(f"{endung}: {anzahl}")

    ausgabe.append("")

    ausgabe.append("Bildinformationen:")
    ausgabe.append("")

    for bild in bilder:
        pfad = os.path.join(bilder_ordner, bild)

        groesse_bytes = os.path.getsize(pfad)
        groesse_mb = groesse_bytes / 1024 / 1024

        gesamtgroesse_mb += groesse_mb
        bilder_mit_groesse.append((bild, groesse_mb))

        if groesse_mb > groesste_groesse_mb:
            groesste_groesse_mb = groesse_mb
            groesstes_bild = bild

        if groesse_mb < kleinste_groesse_mb:
            kleinste_groesse_mb = groesse_mb
            kleinstes_bild = bild

        ausgabe.append(f"Name: {bild}")
        ausgabe.append(f"Größe: {groesse_mb:.2f} MB")
        ausgabe.append("")

    ausgabe.append(f"Insgesamt: {len(bilder)} Bilddateien gefunden.")
    ausgabe.append(f"Gesamtgröße aller Bilder: {gesamtgroesse_mb:.2f} MB")
    ausgabe.append("")

    ausgabe.append("Größtes Bild:")
    ausgabe.append(groesstes_bild)
    ausgabe.append(f"{groesste_groesse_mb:.2f} MB")
    ausgabe.append("")

    ausgabe.append("Kleinstes Bild:")
    ausgabe.append(kleinstes_bild)
    ausgabe.append(f"{kleinste_groesse_mb:.2f} MB")
    ausgabe.append("")

    bilder_sortiert = sorted(
        bilder_mit_groesse,
        key=lambda eintrag: eintrag[1],
        reverse=True
    )

    ausgabe.append("Bilder nach Größe sortiert:")
    ausgabe.append("")

    nummer = 1

    for bild, groesse_mb in bilder_sortiert:
        ausgabe.append(f"{nummer}. {bild} - {groesse_mb:.2f} MB")
        nummer += 1

    bericht_pfad = os.path.join(export_ordner, bericht_datei)

    with open(bericht_pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(ausgabe))

    print("\n".join(ausgabe))
    print("")
    print(f"Bericht wurde gespeichert unter: {bericht_pfad}")