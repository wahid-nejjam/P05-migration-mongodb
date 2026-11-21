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

L'initialisation automatique des comptes sur une instance neuve est documentée et testée ci-dessous.
La procédure globale d'installation et de lancement reste à finaliser.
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

## Initialisation des comptes sur une instance neuve

La configuration compose.init-test.yml permet de tester la création
automatique des comptes sans utiliser le volume de l'instance principale.

- Projet Compose : migration-nosql-init-test.
- Port accessible depuis Windows : 127.0.0.1:27020.
- Volume distinct : mongodb_init_data.
- Script : mongo-init/01-users.js.

Variables d'environnement requises au lancement :

| Variable | Compte |
| --- | --- |
| MONGODB_ADMIN_PASSWORD | admin_projet5 |
| MONGODB_PASSWORD | migration_app |
| MONGODB_READ_PASSWORD | lecture_app |

Les mots de passe sont fournis à l'exécution, sans être enregistrés
dans les fichiers du dépôt.

Sur un volume vide, l'image MongoDB crée admin_projet5 dans admin.
Le script d'initialisation crée ensuite migration_app avec readWrite
et lecture_app avec read dans migration_nosql.

L'initialisation ne se rejoue pas sur un volume déjà initialisé.
Changer les variables ne modifie pas les mots de passe des comptes existants.

### Résultats vérifiés le 20/11/2026

- Connexion administrateur réussie.
- Présence des deux comptes applicatifs et de leurs rôles confirmée.
- Connexion et lecture avec lecture_app réussies : 0 document.
- Écriture avec lecture_app refusée : Unauthorized.
- Requête de mise à jour avec migration_app autorisée :
  acknowledged=true, matchedCount=0, modifiedCount=0, upsertedCount=0.

Le test n'a ajouté ni modifié de document.
La migration complète du CSV sur cette instance neuve a été testée :
55 500 lignes traitées et 55 500 documents stockés.
La comparaison intégrale ne relève aucun document absent ou différent.
Les cinq types BSON contrôlés sont conformes pour les 55 500 documents.

### Commande de démarrage sous PowerShell

Docker Desktop doit être démarré. Depuis le dossier du projet,
exécuter le bloc suivant dans PowerShell :

```powershell
try {
    $comptesTest = @{
        MONGODB_ADMIN_PASSWORD = "admin_projet5"
        MONGODB_PASSWORD = "migration_app"
        MONGODB_READ_PASSWORD = "lecture_app"
    }

    foreach ($variableTest in $comptesTest.Keys) {
        $secretTest = Read-Host "Mot de passe de $($comptesTest[$variableTest])" -AsSecureString
        $valeurTest = [System.Net.NetworkCredential]::new("", $secretTest).Password
        Set-Item -Path "Env:$variableTest" -Value $valeurTest
    }

    docker compose -f compose.init-test.yml config --quiet
    if ($LASTEXITCODE -ne 0) {
        throw "Configuration de test invalide"
    }

    docker compose -f compose.init-test.yml up -d
    if ($LASTEXITCODE -ne 0) {
        throw "Demarrage du test echoue"
    }
}
finally {
    Remove-Item Env:MONGODB_ADMIN_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_READ_PASSWORD -ErrorAction SilentlyContinue
    Remove-Variable secretTest, valeurTest -ErrorAction SilentlyContinue
}
```

Le retour de up -d confirme le lancement du conteneur,
pas la fin de l'initialisation. Consulter ensuite les logs :

```powershell
docker logs --tail 100 migration-nosql-init-test-mongodb-1
```

Les variables sont retirées de la session PowerShell après le lancement.
Elles restent accessibles dans la configuration du conteneur aux personnes
disposant des droits Docker.

## Test du refus d'un type incorrect

Le contrôle des types BSON a également été testé avec une attente
volontairement incorrecte : string à la place de int pour Age.

Cette modification a été réalisée uniquement dans une copie du code
en mémoire, exécutée sur l'instance de test du port 27020.

Résultat : le script déclenche bien une RuntimeError signalant
les types BSON incorrects. Le test négatif est réussi.

Aucun document MongoDB ni fichier Python n'a été modifié par ce test.

## Validation du CSV avant migration

Avant toute connexion à MongoDB et toute écriture, migration.py
contrôle intégralement le CSV :

- présence des 15 colonnes attendues, sans colonne supplémentaire ;
- absence de champ manquant, vide ou composé uniquement d'espaces ;
- conversion des âges et numéros de chambre en entiers ;
- conversion des montants en Decimal128 et refus des montants non finis ;
- conversion des dates au format YYYY-MM-DD ;
- date de sortie supérieure ou égale à la date d'admission ;
- présence d'au moins une ligne de données.

Une anomalie interrompt le traitement avant la connexion à MongoDB.
Les montants négatifs et les doublons sont conservés.

Tests vérifiés le 21/11/2026 :

- CSV source : 55 500 lignes validées.
- CSV temporaire avec Age vide : refus avec ValueError,
  « Ligne 2 : champ vide : Age ».
- Image Docker reconstruite et migration exécutée :
  55 500 lignes traitées et 55 500 documents stockés.
- Comparaison intégrale après cette exécution : aucun écart.
- Contrôle des cinq champs BSON : OK pour les 55 500 documents.

Le fichier est relu pour la migration après sa validation.
Il ne doit pas être modifié entre les deux lectures.
La validation préalable ne rend pas les écritures par lots transactionnelles.

## Installation et lancement principal

### Prérequis

- Docker Desktop démarré avec les conteneurs Linux.
- Docker Compose disponible : docker compose version.
- Fichier healthcare_dataset.csv placé à la racine du projet.
- Dossier mongo-init contenant 01-users.js.

Python installé sur Windows n'est pas nécessaire pour la migration
conteneurisée. Il est nécessaire pour exécuter localement les scripts
Python de vérification, d'export et de réimport.

### Démarrage depuis PowerShell

Depuis le dossier du projet :

```powershell
.\demarrer.ps1
```

Le script demande les mots de passe des trois comptes.
Sur un volume neuf, choisir et conserver ces mots de passe.
Sur le volume existant, saisir les mots de passe actuels de l'instance
principale accessible sur le port 27019.

Le script valide la configuration, démarre MongoDB, attend son état
healthy, construit l'image de migration et exécute migration.py.

Sur un volume neuf, les comptes sont créés automatiquement.
Sur un volume déjà initialisé, les comptes existants sont conservés.

Le CSV est monté en lecture seule. Les données MongoDB sont conservées
dans le volume mongodb_data.

Les variables de mots de passe sont retirées de la session après
l'exécution. Elles restent accessibles dans la configuration des
conteneurs aux personnes disposant des droits Docker.

### Résultat vérifié le 21/11/2026

Les commandes utilisées par le script ont été exécutées avec succès
sur le volume principal existant :

- 55 500 lignes traitées et 55 500 documents stockés.
- Comparaison complète après migration : aucun écart.
- Contrôle des cinq champs BSON : OK.

La syntaxe du fichier demarrer.ps1 a également été vérifiée.
Le lancement de demarrer.ps1 a été testé avec succès le 21/11/2026
sur le volume principal existant : 55 500 documents et contrôle du nombre OK.

### Arrêt de MongoDB

```powershell
docker stop migration-nosql-mongodb-1
```

Cette commande arrête le conteneur et conserve son volume.

### Autorisation temporaire des scripts PowerShell

Si PowerShell indique que l'exécution des scripts est désactivée,
autoriser les scripts locaux uniquement pour le terminal courant :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\demarrer.ps1
```

Ce réglage disparaît à la fermeture du terminal.
