import os

URI_VERIFICATION = os.environ.get(
    "MONGODB_VERIFY_URI",
    "mongodb://127.0.0.1:27019/"
)


from getpass import getpass

mot_de_passe = getpass("Mot de passe de lecture_app : ")


import csv

from pymongo import MongoClient
from migration import CHEMIN_CSV, convertir_ligne


nombre_verifies = 0
nombre_ecarts = 0
exemples_ecarts = []

with MongoClient(
       URI_VERIFICATION,
    username="lecture_app",
    password=mot_de_passe,
    authSource="migration_nosql",
    serverSelectionTimeoutMS=5000
) as client:

    collection = client["migration_nosql"]["sejours"]

    with CHEMIN_CSV.open(
        encoding="utf-8-sig", newline=""
    ) as fichier:

        lecteur = csv.DictReader(fichier)

        for numero_ligne, ligne in enumerate(lecteur, start=2):
            attendu = convertir_ligne(ligne)
            attendu["_id"] = f"healthcare_ligne_{numero_ligne}"

            obtenu = collection.find_one(
                {"_id": attendu["_id"]}
            )

            nombre_verifies += 1

            if obtenu != attendu:
                nombre_ecarts += 1

                if len(exemples_ecarts) < 5:
                    exemples_ecarts.append(numero_ligne)

            # Afficher la progression
            if nombre_verifies % 5000 == 0:
                print(
                    "Documents vérifiés :",
                    nombre_verifies,
                    flush=True
                )

    nombre_stockes = collection.count_documents({})

print("\nRésultat du contrôle :")
print("Documents vérifiés :", nombre_verifies)
print("Documents stockés :", nombre_stockes)
print("Documents absents ou différents :", nombre_ecarts)
print("Premières lignes en écart :", exemples_ecarts)

if nombre_ecarts or nombre_stockes != nombre_verifies:
    raise RuntimeError("Échec du contrôle après migration")

print("Comparaison complète : OK")


with MongoClient(
        URI_VERIFICATION,
    username="lecture_app",
    password=mot_de_passe,
    authSource="migration_nosql",
    serverSelectionTimeoutMS=5000
) as client:

    collection = client["migration_nosql"]["sejours"]

    resultats = collection.aggregate([
        {
            "$group": {
                "_id": {
                    "age": {"$type": "$Age"},
                    "chambre": {"$type": "$Room Number"},
                    "montant": {"$type": "$Billing Amount"},
                    "admission": {"$type": "$Date of Admission"},
                    "sortie": {"$type": "$Discharge Date"}
                },
                "nombre": {"$sum": 1}
            }
        }
    ])

    types_attendus = {
    "age": "int",
    "chambre": "int",
    "montant": "decimal",
    "admission": "date",
    "sortie": "date"
}

    total_types = 0
    types_incorrects = []

    for resultat in resultats:
        print("Types stockés :", resultat["_id"])
        print("Nombre de documents :", resultat["nombre"])

        total_types += resultat["nombre"]

        if resultat["_id"] != types_attendus:
            types_incorrects.append(resultat)

    if types_incorrects:
        raise RuntimeError(
            f"Types BSON incorrects : {types_incorrects}"
        )

    if total_types == 0 or total_types != nombre_verifies:
        raise RuntimeError(
            "Nombre incohérent lors du contrôle des types BSON"
        )

    print("Contrôle des types BSON : OK")
