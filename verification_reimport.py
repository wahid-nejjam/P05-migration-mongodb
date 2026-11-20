from pymongo import MongoClient

nom_test = "sejours_reimport_test_20261119_215902_552177"
nombre_verifies = 0
nombre_ecarts = 0

with MongoClient(
    "mongodb://127.0.0.1:27018/",
    serverSelectionTimeoutMS=5000
) as client:

    base = client["migration_nosql"]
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