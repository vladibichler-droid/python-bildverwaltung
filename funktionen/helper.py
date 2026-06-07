import os


STANDARD_BILDER_ORDNER = "/Users/vladislavbichler/Desktop/bilder"

BILD_ENDUNGEN = (
    ".jpg",
    ".jpeg",
    ".png",
    ".heic",
    ".gif",
    ".webp",
)


def erstelle_export_ordner():
    if not os.path.exists("exports"):
        os.mkdir("exports")


def bereinige_ordnerpfad(ordner_pfad):
    ordner_pfad = ordner_pfad.strip()

    if ordner_pfad == "":
        return STANDARD_BILDER_ORDNER

    if ordner_pfad.startswith("'") and ordner_pfad.endswith("'"):
        ordner_pfad = ordner_pfad[1:-1]

    if ordner_pfad.startswith('"') and ordner_pfad.endswith('"'):
        ordner_pfad = ordner_pfad[1:-1]

    return ordner_pfad