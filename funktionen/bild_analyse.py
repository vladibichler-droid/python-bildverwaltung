import os


def analysiere_bilder():
    bilder_ordner = "bilder"

    bild_endungen = [".jpg", ".jpeg", ".png", ".heic", ".gif", ".webp"]

    dateien = os.listdir(bilder_ordner)

    bilder = []

    for datei in dateien:
        datei_klein = datei.lower()

        if datei_klein.endswith(tuple(bild_endungen)):
            bilder.append(datei)

    gesamtgroesse_mb = 0

    groesstes_bild = ""
    groesste_groesse_mb = 0

    kleinstes_bild = ""
    kleinste_groesse_mb = float("inf")

    bilder_mit_groesse = []

    print("Bildinformationen:\n")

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

        print(f"Name: {bild}")
        print(f"Größe: {groesse_mb:.2f} MB")
        print()

    print(f"Insgesamt: {len(bilder)} Bilddateien gefunden.")
    print(f"Gesamtgröße aller Bilder: {gesamtgroesse_mb:.2f} MB")

    print("\nGrößtes Bild:")
    print(groesstes_bild)
    print(f"{groesste_groesse_mb:.2f} MB")

    print("\nKleinstes Bild:")
    print(kleinstes_bild)
    print(f"{kleinste_groesse_mb:.2f} MB")

    bilder_sortiert = sorted(
        bilder_mit_groesse,
        key=lambda eintrag: eintrag[1],
        reverse=True
    )

    print("\nBilder nach Größe sortiert:\n")

    nummer = 1

    for bild, groesse_mb in bilder_sortiert:
        print(f"{nummer}. {bild} - {groesse_mb:.2f} MB")
        nummer += 1