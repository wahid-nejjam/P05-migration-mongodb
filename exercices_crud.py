"""Analyse du CSV et exercices CRUD dans sejours_test."""

from getpass import getpass


def main():
    mot_de_passe = getpass("Mot de passe de migration_app sur 27019 : ")
    import csv
    from pathlib import Path

    chemin_csv = Path(__file__).resolve().parent / "healthcare_dataset.csv"

    with chemin_csv.open(encoding="utf-8-sig", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        colonnes = lecteur.fieldnames

        valeurs_vides = {colonne: 0 for colonne in colonnes}
        lignes_uniques = set()
        nombre_lignes = 0
        nombre_doublons = 0

        for ligne in lecteur:
            nombre_lignes += 1

            # Compter les champs absents, vides ou contenant des espaces.
            for colonne in colonnes:
                valeur = ligne[colonne]
                if valeur is None or valeur.strip() == "":
                    valeurs_vides[colonne] += 1

            # Comparer toutes les valeurs de la ligne, sans les modifier.
            signature = tuple(ligne[colonne] for colonne in colonnes)

            if signature in lignes_uniques:
                nombre_doublons += 1
            else:
                lignes_uniques.add(signature)

    print("Nombre de colonnes :", len(colonnes))
    print("Nombre de lignes :", nombre_lignes)
    print("Doublons exacts au-delà de la première occurrence :", nombre_doublons)
    print("Nombre de lignes distinctes :", len(lignes_uniques))

    print("\nValeurs vides par colonne :")
    for colonne, nombre in valeurs_vides.items():
        print(f"{colonne} : {nombre}")


    from datetime import datetime
    from decimal import Decimal, InvalidOperation

    erreurs = {
        "age_invalide": 0,
        "chambre_invalide": 0,
        "montant_invalide": 0,
        "dates_invalides": 0,
        "sortie_avant_admission": 0,
        "montant_negatif": 0,
    }

    with chemin_csv.open(encoding="utf-8-sig", newline="") as fichier:
        lecteur = csv.DictReader(fichier)

        for ligne in lecteur:
            try:
                int(ligne["Age"])
            except (ValueError, TypeError):
                erreurs["age_invalide"] += 1

            try:
                int(ligne["Room Number"])
            except (ValueError, TypeError):
                erreurs["chambre_invalide"] += 1

            try:
                montant = Decimal(ligne["Billing Amount"])

                if not montant.is_finite():
                    erreurs["montant_invalide"] += 1
                elif montant < 0:
                    erreurs["montant_negatif"] += 1
            except (InvalidOperation, ValueError, TypeError):
                erreurs["montant_invalide"] += 1

            try:
                admission = datetime.strptime(
                    ligne["Date of Admission"], "%Y-%m-%d"
                )
                sortie = datetime.strptime(
                    ligne["Discharge Date"], "%Y-%m-%d"
                )
            except (ValueError, TypeError):
                erreurs["dates_invalides"] += 1
            else:
                if sortie < admission:
                    erreurs["sortie_avant_admission"] += 1

    print("\nContrôle des nombres et des dates :")
    for controle, nombre in erreurs.items():
        print(f"{controle} : {nombre}")


    # Examiner les montants négatifs
    montants_negatifs = []

    with chemin_csv.open(encoding="utf-8-sig", newline="") as fichier:
        lecteur = csv.DictReader(fichier)

        for numero_ligne, ligne in enumerate(lecteur, start=2):
            try:
                montant = Decimal(ligne["Billing Amount"])
            except (InvalidOperation, ValueError, TypeError):
                continue

            if montant.is_finite() and montant < 0:
                montants_negatifs.append((numero_ligne, montant))

    print("\nAnalyse des montants négatifs :")
    print("Nombre :", len(montants_negatifs))

    if montants_negatifs:
        montants = [montant for _, montant in montants_negatifs]

        print("Montant le plus négatif :", min(montants))
        print("Montant négatif le plus proche de zéro :", max(montants))

        print("\nLes 5 premiers exemples :")
        for numero_ligne, montant in montants_negatifs[:5]:
            print(f"Ligne CSV {numero_ligne} : {montant}")


    from pprint import pprint
    from bson.decimal128 import Decimal128

    # Lire uniquement la première ligne de données
    with chemin_csv.open(encoding="utf-8-sig", newline="") as fichier:
        premiere_ligne = next(csv.DictReader(fichier))

    # Conserver les 15 champs du CSV
    document = dict(premiere_ligne)

    # Convertir les champs numériques
    document["Age"] = int(premiere_ligne["Age"])
    document["Room Number"] = int(premiere_ligne["Room Number"])
    document["Billing Amount"] = Decimal128(
        premiere_ligne["Billing Amount"]
    )

    # Convertir les dates
    for champ in ("Date of Admission", "Discharge Date"):
        document[champ] = datetime.strptime(
            premiere_ligne[champ], "%Y-%m-%d"
        )

    print("\nPremier document préparé :")
    pprint(document)

    print("\nTypes des champs convertis :")
    for champ in (
        "Age",
        "Room Number",
        "Billing Amount",
        "Date of Admission",
        "Discharge Date",
    ):
        print(f"{champ} : {type(document[champ]).__name__}")


    from pymongo import MongoClient

    with MongoClient(
        "mongodb://127.0.0.1:27019/",
        username="migration_app",
        password=mot_de_passe,
        authSource="migration_nosql",
        serverSelectionTimeoutMS=5000
    ) as client:

        base = client["migration_nosql"]
        collection = base["sejours_test"]

        # Identifiant stable pour ce seul document de test
        document["_id"] = "test_ligne_csv_2"

        # Insérer uniquement si ce document n'existe pas encore
        resultat = collection.update_one(
            {"_id": document["_id"]},
            {"$setOnInsert": document},
            upsert=True
        )

        if resultat.upserted_id is not None:
            print("\nDocument inséré :", resultat.upserted_id)
        else:
            print("\nLe document de test existe déjà.")

        # Relire le document depuis MongoDB
        document_relu = collection.find_one(
            {"_id": document["_id"]}
        )

        print("\nDocument relu depuis MongoDB :")
        pprint(document_relu)

        print("\nDonnées identiques :", document_relu == document)



    with MongoClient(
        "mongodb://127.0.0.1:27019/",
        username="migration_app",
        password=mot_de_passe,
        authSource="migration_nosql",
        serverSelectionTimeoutMS=5000
    ) as client:

        collection = client["migration_nosql"]["sejours_test"]

        resultat = collection.update_one(
            {"_id": "test_ligne_csv_2"},
            {"$set": {"verification_test": True}}
        )

        print("\nDocuments trouvés :", resultat.matched_count)
        print("Documents modifiés :", resultat.modified_count)

        document_modifie = collection.find_one(
            {"_id": "test_ligne_csv_2"}
        )

        print(
            "Champ de vérification :",
            document_modifie.get("verification_test")
        )



    with MongoClient(
        "mongodb://127.0.0.1:27019/",
        username="migration_app",
        password=mot_de_passe,
        authSource="migration_nosql",
        serverSelectionTimeoutMS=5000
    ) as client:

        collection = client["migration_nosql"]["sejours_test"]

        resultat = collection.delete_one(
            {"_id": "test_ligne_csv_2"}
        )

        print("\nDocuments supprimés :", resultat.deleted_count)

        document_restant = collection.find_one(
            {"_id": "test_ligne_csv_2"}
        )

        print("Document absent :", document_restant is None)


if __name__ == "__main__":
    main()
