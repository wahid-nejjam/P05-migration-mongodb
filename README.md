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

La procédure d'installation et l'initialisation des comptes restent à documenter.
Les scripts d'export, de réimport et de comparaison utilisent désormais
l'instance authentifiée sur le port 27019.
La procédure d'export et de réimport est décrite ci-dessous.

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

## Export et réimport avec authentification

MongoDB doit être démarré et les comptes lecture_app et migration_app
doivent déjà exister dans la base migration_nosql.

Exécuter les commandes suivantes dans la Console Python de JupyterLab,
une à la fois :

```python
%run export_mongodb.py
%run reimport_mongodb.py
%run verification_reimport.py
```

1. Export : saisir le mot de passe de lecture_app.
   Le fichier exports/sejours.jsonl existant est remplacé.
2. Réimport : saisir le mot de passe de migration_app.
   Une nouvelle collection de test horodatée est créée.
   Conserver le nom affiché.
3. Vérification : saisir ce nom exact, puis le mot de passe de lecture_app.
   Le script compare chaque document source avec sa copie par _id.

L'export utilise le format Extended JSON canonique pour conserver
les types BSON lors du réimport.

Résultat vérifié le 20/11/2026 :

- Collection : sejours_reimport_test_20261120_142848_149350.
- Documents source comparés : 55 500.
- Documents dans la copie : 55 500.
- Documents absents ou différents : 0.
- Réimportation fidèle : OK.

Le nom de collection change à chaque nouveau réimport.
Les mots de passe sont demandés à l'exécution et ne sont pas écrits
dans les scripts.
