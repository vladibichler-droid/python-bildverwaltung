import os


def analysiere_bilder():
    bilder_ordner = "bilder"
    export_ordner = "exports"
    bericht_datei = "bericht.txt"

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