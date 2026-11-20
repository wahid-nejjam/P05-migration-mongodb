from datetime import datetime, timezone
from pathlib import Path
from getpass import getpass
from bson import json_util
from pymongo import MongoClient


CHEMIN_EXPORT = (
    Path(__file__).resolve().parent / "exports" / "sejours.jsonl"
)


def main():
    # Une collection distincte à chaque essai
    suffixe = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S_%f"
    )
    nom_collection = f"sejours_reimport_test_{suffixe}"

    nombre_lus = 0
    lot = []

    mot_de_passe = getpass("Mot de passe de migration_app : ")

    with MongoClient(
        "mongodb://127.0.0.1:27019/",
        username="migration_app",
        password=mot_de_passe,
        authSource="migration_nosql",
        serverSelectionTimeoutMS=5000
    ) as client:

        base = client["migration_nosql"]
        collection = base.create_collection(nom_collection)

        print("Collection de test :", nom_collection, flush=True)

        with CHEMIN_EXPORT.open(encoding="utf-8") as fichier:
            for ligne in fichier:
                document = json_util.loads(ligne)
                lot.append(document)
                nombre_lus += 1

                if len(lot) == 1000:
                    collection.insert_many(lot)
                    lot.clear()
                    print(
                        "Documents réimportés :",
                        nombre_lus,
                        flush=True
                    )

            if lot:
                collection.insert_many(lot)

        nombre_stockes = collection.count_documents({})

        print("\nDocuments lus dans l’export :", nombre_lus)
        print("Documents réimportés :", nombre_stockes)

        if nombre_lus == 0 or nombre_stockes != nombre_lus:
            raise RuntimeError("Échec du contrôle de réimportation")

        print("Vérification du nombre : OK")


if __name__ == "__main__":
    main()