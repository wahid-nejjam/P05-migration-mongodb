# Projet 5 - Migration CSV vers MongoDB

Auteur : NEJJAM Wahid

## Objectif

Migrer les données de healthcare_dataset.csv vers MongoDB,
contrôler leur intégrité et exécuter la migration avec Docker Compose.

## Résultats vérifiés

- 55 500 lignes source et 55 500 documents stockés.
- Comparaison complète : aucun document absent ou différent.
- Types contrôlés : entiers, Decimal128 et dates BSON.
- Persistance des données après recréation du conteneur MongoDB.
- Authentification activée et droits de lecture/écriture testés.

## Organisation

| Fichier | Fonction |
| --- | --- |
| migration.py | Chargement du CSV dans MongoDB |
| verification_migration.py | Comparaison du CSV avec les documents stockés |
| exercices_crud.py | Exercices de manipulation des documents |
| export_mongodb.py | Export des documents |
| reimport_mongodb.py | Réimport dans une collection de test |
| verification_reimport.py | Vérification du réimport |
| Dockerfile | Construction de l'image de migration |
| docker-compose.yml | Configuration des services et des volumes |
| requirements.txt | Dépendances Python |

## Données et accès

Le CSV, les exports et les fichiers de secrets sont exclus de Git.

Les comptes MongoDB créés sont :

- admin_projet5 : administration ;
- migration_app : lecture et écriture dans migration_nosql ;
- lecture_app : lecture seule dans migration_nosql.

Aucun mot de passe ne doit être enregistré dans le dépôt.

## État du projet

La migration et les contrôles décrits ci-dessus ont été exécutés.

La procédure d'installation, l'initialisation des comptes et les
instructions d'exécution restent à documenter. Les scripts d'export
et de réimport doivent encore être harmonisés avec l'instance authentifiée.

## Schéma des documents

Base : migration_nosql
Collection : sejours

Chaque document représente une ligne du CSV, correspondant à un séjour.
Le nom ne constitue pas un identifiant unique de patient.

| Champ | Type BSON |
| --- | --- |
| _id | string |
| Name | string |
| Age | int |
| Gender | string |
| Blood Type | string |
| Medical Condition | string |
| Date of Admission | date |
| Doctor | string |
| Hospital | string |
| Insurance Provider | string |
| Billing Amount | decimal (Decimal128) |
| Room Number | int |
| Admission Type | string |
| Discharge Date | date |
| Medication | string |
| Test Results | string |

## Choix de migration

- Les 55 500 lignes sont conservées.
- Les 534 occurrences supplémentaires de doublons exacts sont conservées.
- Les 108 montants négatifs sont conservés, faute de règle métier autorisant leur suppression.
- Les textes sont conservés sans normalisation.
- Les identifiants suivent le modèle healthcare_ligne_2, à partir du numéro de ligne du CSV.
- Le traitement utilise des lots de 1 000 opérations.
- Un index non unique idx_name est créé sur Name.

Relancer la migration avec le même CSV inchangé remplace les documents
correspondants sans augmenter leur nombre. Cette propriété ne garantit
pas une synchronisation correcte si le CSV est réordonné ou raccourci.

## Connexions

- Depuis Windows : 127.0.0.1:27019 pour l'instance Docker Compose.
- Depuis le conteneur de migration : mongodb:27017.
- L'ancienne instance de pratique sur le port 27018 est distincte.

Le volume MongoDB conserve les données après recréation du conteneur.
Il ne constitue pas une sauvegarde indépendante.
