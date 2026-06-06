import hashlib
import os
import shutil


def berechne_datei_hash(dateipfad):
    hash_wert = hashlib.md5()

    with open(dateipfad, "rb") as datei:
        for block in iter(lambda: datei.read(4096), b""):
            hash_wert.update(block)

    return hash_wert.hexdigest()


def analysiere_bilder():
    bilder_ordner = "bilder"
    sortier_ordner = "sortiert"
    export_ordner = "exports"
    bericht_datei = "bericht.txt"

    bild_endungen = [".jpg", ".jpeg", ".png", ".heic", ".gif", ".webp"]

    ausgabe = []

    ausgabe.append("Bildanalyse-Bericht")
    ausgabe.append("===================")
    ausgabe.append("")
    ausgabe.append("DUPLIKAT-PRÜFUNG")
    ausgabe.append("Es werden keine Dateien gelöscht oder verschoben.")
    ausgabe.append("")

    bild_pfade = []

    for basis_ordner in [bilder_ordner, sortier_ordner]:
        if os.path.exists(basis_ordner):
            for aktueller_ordner, unterordner, dateien in os.walk(basis_ordner):
                for datei in dateien:
                    datei_klein = datei.lower()

                    if datei_klein.endswith(tuple(bild_endungen)):
                        pfad = os.path.join(aktueller_ordner, datei)
                        bild_pfade.append(pfad)

    hashes = {}

    for pfad in bild_pfade:
        datei_hash = berechne_datei_hash(pfad)

        if datei_hash in hashes:
            hashes[datei_hash].append(pfad)
        else:
            hashes[datei_hash] = [pfad]

    duplikat_gruppen = []

    for datei_hash, pfade in hashes.items():
        if len(pfade) > 1:
            duplikat_gruppen.append(pfade)

    ausgabe.append(f"Geprüfte Bilddateien: {len(bild_pfade)}")
    ausgabe.append(f"Duplikat-Gruppen gefunden: {len(duplikat_gruppen)}")
    ausgabe.append("")

    if len(duplikat_gruppen) == 0:
        ausgabe.append("Keine Duplikate gefunden.")
    else:
        ausgabe.append("Gefundene Duplikate:")
        ausgabe.append("")

        nummer = 1

        for gruppe in duplikat_gruppen:
            ausgabe.append(f"Duplikat-Gruppe {nummer}:")

            for pfad in gruppe:
                ausgabe.append(f"- {pfad}")

            ausgabe.append("")
            nummer += 1

    bericht_pfad = os.path.join(export_ordner, bericht_datei)

    with open(bericht_pfad, "w", encoding="utf-8") as datei:
        datei.write("\n".join(ausgabe))

    print("\n".join(ausgabe))
    print("")
    print(f"Bericht wurde gespeichert unter: {bericht_pfad}")