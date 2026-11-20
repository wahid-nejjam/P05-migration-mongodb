import csv
import os
from datetime import datetime
from pathlib import Path
from pprint import pprint
from pymongo import MongoClient, ReplaceOne

from bson.decimal128 import Decimal128


CHEMIN_CSV = (
    Path(__file__).resolve().parent / "healthcare_dataset.csv"
)

MONGODB_URI = os.environ.get(
    "MONGODB_URI",
    "mongodb://127.0.0.1:27018/"
)

MONGODB_USER = os.environ.get("MONGODB_USER")
MONGODB_PASSWORD = os.environ.get("MONGODB_PASSWORD")
MONGODB_AUTH_SOURCE = os.environ.get(
    "MONGODB_AUTH_SOURCE",
    "migration_nosql"
)

def convertir_ligne(ligne):
    """Convertir une ligne CSV en document pour MongoDB."""
    document = dict(ligne)

    document["Age"] = int(ligne["Age"])
    document["Room Number"] = int(ligne["Room Number"])
    document["Billing Amount"] = Decimal128(
        ligne["Billing Amount"]
    )

    for champ in ("Date of Admission", "Discharge Date"):
        document[champ] = datetime.strptime(
            ligne[champ], "%Y-%m-%d"
        )

    return document


def main():
    nombre_lignes = 0
    operations = []

    with MongoClient(
        MONGODB_URI,
        username=MONGODB_USER,
        password=MONGODB_PASSWORD,
        authSource=MONGODB_AUTH_SOURCE,
        serverSelectionTimeoutMS=5000
    ) as client:

        client.admin.command("ping")
        collection = client["migration_nosql"]["sejours"]
        collection.create_index([("Name", 1)], name="idx_name")

        with CHEMIN_CSV.open(
            encoding="utf-8-sig", newline=""
        ) as fichier:
            lecteur = csv.DictReader(fichier)

            for numero_ligne, ligne in enumerate(lecteur, start=2):
                document = convertir_ligne(ligne)

                # Identifiant lié à la ligne du CSV source
                document["_id"] = f"healthcare_ligne_{numero_ligne}"

                operations.append(
                    ReplaceOne(
                        {"_id": document["_id"]},
                        document,
                        upsert=True
                    )
                )
                nombre_lignes += 1

                if len(operations) == 1000:
                    collection.bulk_write(operations)
                    operations.clear()
                    print("Lignes traitées :", nombre_lignes)

            # Écrire le dernier lot incomplet
            if operations:
                collection.bulk_write(operations)

        nombre_documents = collection.count_documents({})

        print("\nLignes source traitées :", nombre_lignes)
        print("Documents dans sejours :", nombre_documents)

        if nombre_documents != nombre_lignes:
            raise RuntimeError(
                "Le nombre de documents diffère du nombre de lignes"
            )

        print("Vérification du nombre : OK")


if __name__ == "__main__":
    main()
