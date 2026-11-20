from pathlib import Path
from getpass import getpass
from bson import json_util
from pymongo import MongoClient


DOSSIER_EXPORT = Path(__file__).resolve().parent / "exports"


def main():
    DOSSIER_EXPORT.mkdir(exist_ok=True)

    chemin_export = DOSSIER_EXPORT / "sejours.jsonl"
    nombre_exportes = 0

    mot_de_passe = getpass("Mot de passe de lecture_app : ")

    with MongoClient(
        "mongodb://127.0.0.1:27019/",
        username="lecture_app",
        password=mot_de_passe,
        authSource="migration_nosql",
        serverSelectionTimeoutMS=5000
    ) as client:

        collection = client["migration_nosql"]["sejours"]

        with chemin_export.open(
            "w", encoding="utf-8", newline="\n"
        ) as fichier:

            for document in collection.find({}).batch_size(1000):
                texte = json_util.dumps(
                    document,
                    json_options=json_util.CANONICAL_JSON_OPTIONS
                )

                fichier.write(texte + "\n")
                nombre_exportes += 1

                if nombre_exportes % 5000 == 0:
                    print(
                        "Documents exportés :",
                        nombre_exportes,
                        flush=True
                    )

    print("\nTotal exporté :", nombre_exportes)
    print("Fichier créé :", chemin_export)


if __name__ == "__main__":
    main()
