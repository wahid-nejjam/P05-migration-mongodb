from pymongo import MongoClient
from getpass import getpass

nom_test = input("Nom exact de la collection de test : ").strip()
if not nom_test.startswith("sejours_reimport_test_"):
    raise ValueError("Le nom doit commencer par sejours_reimport_test_")
nombre_verifies = 0
nombre_ecarts = 0

mot_de_passe = getpass("Mot de passe de lecture_app : ")

with MongoClient(
    "mongodb://127.0.0.1:27019/",
    username="lecture_app",
    password=mot_de_passe,
    authSource="migration_nosql",
    serverSelectionTimeoutMS=5000
) as client:

    base = client["migration_nosql"]
    if nom_test not in base.list_collection_names():
        raise ValueError("Collection de test introuvable : " + nom_test)
    source = base["sejours"]
    copie = base[nom_test]

    for document in source.find({}).batch_size(1000):
        document_reimporte = copie.find_one(
            {"_id": document["_id"]}
        )

        nombre_verifies += 1

        if document_reimporte != document:
            nombre_ecarts += 1

        if nombre_verifies % 5000 == 0:
            print(
                "Documents comparés :",
                nombre_verifies,
                flush=True
            )

    nombre_copie = copie.count_documents({})

print("\nDocuments source comparés :", nombre_verifies)
print("Documents dans la copie :", nombre_copie)
print("Documents absents ou différents :", nombre_ecarts)

if nombre_verifies == 0 or nombre_ecarts or nombre_copie != nombre_verifies:
    raise RuntimeError("Échec de la comparaison après réimportation")

print("Réimportation fidèle : OK")