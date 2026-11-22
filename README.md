<div align="center">

# Projet 5 · Migration CSV vers MongoDB

### Maintenez et documentez un système de stockage des données sécurisé et performant

**NEJJAM Wahid** · Data Engineering · OpenClassrooms

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-8.0-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-Lancement-17364D?style=for-the-badge)

**Valider la source · Migrer les séjours · Prouver la fidélité · Maîtriser les accès**

</div>

| Volume source | Documents stockés | Comparaison complète | Champs source |
| :---: | :---: | :---: | :---: |
| **55 500 lignes** | **55 500 documents** | **0 écart** | **15 champs** |

> Résultats consignés lors des exécutions des **20 et 21 novembre 2026**. Les badges décrivent les technologies : ils ne représentent pas une exécution automatique de tests. Les commandes ci-dessous permettent de reproduire les opérations et de contrôler leurs nouveaux résultats.

**Déjà prêt à lancer ?** Depuis la racine du dépôt, après avoir suivi les [prérequis](#installation), exécuter dans PowerShell :

```powershell
.\demarrer.ps1
python verification_migration.py
```

La première commande demande les secrets de lancement ; la seconde demande celui du compte lecteur et contrôle le contenu.

## Sommaire

- [1. Besoin et périmètre](#besoin)
- [2. Workflow de toutes les tâches](#workflow)
- [3. Architecture et connexions](#architecture)
- [4. Fichiers et responsabilités](#fichiers)
- [5. Installation et lancement](#installation)
- [6. Exécutions et contrôles](#executions)
- [7. Dictionnaire des 15 champs](#dictionnaire)
- [8. Authentification et droits](#droits)
- [9. Export et réimport](#export)
- [10. Instance neuve et tests négatifs](#tests)
- [11. Résultats et preuves](#resultats)
- [12. Limites et évolutions](#limites)
- [13. Préparation de la remise](#remise)

<a id="besoin"></a>
## 1. Besoin et périmètre

Dans le scénario de la mission, **Boris**, chef de projet chez **DataSoluTech**, demande de migrer un fichier de séjours médicaux vers MongoDB et de rendre cette migration reproductible avec Docker.

| Fonction | Réponse du projet |
| --- | --- |
| **FP1 · Migrer fidèlement** | Valider le CSV, conserver ses valeurs, typer les champs et comparer les documents stockés. |
| **FP2 · Permettre l’exploitation** | Fournir des accès différenciés, des opérations CRUD, un index et des exports typés. |
| **Qualité** | Refus d’une source invalide avant connexion du script à MongoDB ; contrôles après chargement. |
| **Portabilité et persistance** | Services MongoDB et Python décrits par Compose ; CSV monté en lecture seule et volume de données. |
| **Reproductibilité** | Scripts versionnés, dépendances fixées, lancement PowerShell et procédures explicites. |
| **Étude cloud** | Recherches sur les options AWS ; le déploiement cloud reste hors des exécutions réalisées. |

**Grain retenu : un document par ligne de séjour.** Le nom ne constitue pas un identifiant unique de patient.

<a id="workflow"></a>
## 2. Workflow de toutes les tâches

Le diagramme représente l’ordre de travail et les décisions de contrôle. La migration est automatisée par le lanceur ; les vérifications, exercices et exports se déclenchent séparément. Il ne s’agit pas d’une chaîne CI/CD exécutée par GitHub Actions.

```mermaid
flowchart TD
    P["Préparer le dépôt et le CSV local"] --> L["Lancer demarrer.ps1"]
    L --> D["Valider Compose et attendre MongoDB"]
    D --> V["migration.py : valider tout le CSV"]
    V --> Q{"CSV valide ?"}
    Q -->|Non| E["Arrêter avant connexion du script"]
    E --> C["Corriger la copie source et relancer"]
    C --> V
    Q -->|Oui| M["Convertir et écrire par lots de 1 000"]
    M --> N["Contrôler le nombre de documents"]
    N --> R["verification_migration.py : comparer et typer"]
    R --> T{"Aucun écart et types conformes ?"}
    T -->|Non| I["Diagnostiquer les écarts"]
    I --> C
    T -->|Oui| A["Tester les droits et les opérations CRUD"]
    A --> X["Examiner index, rejeu et persistance"]
    X --> O["Exporter les documents typés"]
    O --> J["Réimporter dans une collection distincte"]
    J --> K["Comparer la copie à la source MongoDB"]
    K --> F["Documenter les résultats et préparer la remise"]
    W["Étudier AWS sans déployer"] --> F
    classDef traitement fill:#e8f2ff,stroke:#3776ab,color:#17364d
    classDef preuve fill:#e5f7f2,stroke:#00897b,color:#17364d
    classDef incident fill:#fff1ed,stroke:#bd4b32,color:#6d2417
    class P,L,D,V,M,N traitement
    class R,A,X,O,J,K,F preuve
    class E,C,I incident
```

### Tableau des tâches et des exécutions

**Repères :** A1 préparation, A2 migration, A3 preuves, A4 accès, A5 environnement, A6 exploitation, A7 documentation. **A8** couvre le diagnostic transversal des erreurs.

| Ordre | Tâche | Où / avec quoi | Résultat à contrôler |
| --- | --- | --- | --- |
| 1 · A7 | Récupérer les scripts | Git : `git clone`, puis `git status -sb` | Dépôt accessible et révision connue. |
| 2 · A5 | Préparer Docker et les dépendances locales | PowerShell : `docker info`, `docker compose version`, `python -m pip install -r requirements.txt` | Moteur disponible ; interpréteur local prêt pour les contrôles. |
| 3 · A1 | Placer le CSV à la racine | Fichier local `healthcare_dataset.csv` | Source présente, sans l’ajouter à Git. |
| 4 · A1 | Valider la source seule | `verifier_csv` dans [migration.py](migration.py) ; commande en section 6 | 15 colonnes et 55 500 lignes valides pour le fichier étudié. |
| 5 · A4/A5 | Initialiser et démarrer MongoDB | PowerShell : `.\demarrer.ps1` ; [01-users.js](mongo-init/01-users.js) sur volume vide | Comptes créés à la première initialisation ; état healthy. |
| 6 · A2 | Charger les séjours | `migration.py`, exécuté par le même lanceur | 55 500 documents ; lots de 1 000 puis dernier lot de 500. |
| 7 · A3 | Comparer et contrôler les types | `python verification_migration.py` | 0 absent ou différent ; cinq champs BSON conformes. |
| 8 · A4 | Tester les droits | Shell MongoDB connecté en `lecture_app` | Lecture autorisée ; écriture refusée. |
| 9 · A6 | Profiler et pratiquer le CRUD | `python exercices_crud.py` | Comptages qualité et création, lecture, modification, suppression d’un document de test. |
| 10 · A6 | Examiner l’index | `getIndexes` et `explain` dans mongosh | `idx_name` sur `Name` ; statistiques de la recherche testée. |
| 11 · A2/A5 | Rejouer le même CSV | PowerShell : `.\demarrer.ps1`, puis contrôle complet | Total stable et contenu conforme pour la source inchangée. |
| 12 · A5 | Vérifier la persistance | Recréation du conteneur en conservant son volume | Documents présents avant toute nouvelle migration. |
| 13 · A6 | Exporter | `python export_mongodb.py` | `exports/sejours.jsonl` ; 55 500 documents dans l’essai consigné. |
| 14 · A6 | Réimporter | `python reimport_mongodb.py` | Nouvelle collection `sejours_reimport_test_<horodatage>`. |
| 15 · A3/A6 | Comparer le réimport | `python verification_reimport.py` | 0 écart et effectifs identiques. |
| 16 · A4/A5 | Tester un volume neuf isolé | [compose.init-test.yml](compose.init-test.yml), port 27020 | Création automatique des comptes et migration contrôlée. |
| 17 · A1/A3 | Vérifier les refus attendus | CSV temporaire avec `Age` vide ; attente BSON incorrecte dans une copie en mémoire | Erreurs bloquantes documentées en section 10. |
| 18 · A7 | Enregistrer le travail | `git diff --check`, revue des fichiers, commit et push | Code et documentation versionnés ; données et secrets exclus. |
| 19 · Étude | Comparer les options AWS | Recherche documentaire et échanges avec le mentor | Utilité, limites et critères de coût explicités ; aucun déploiement annoncé. |
| 20 · A7 | Préparer la remise et l’oral | README, lien GitHub, Compose, présentation et autoévaluation | Fichiers cohérents, accès évaluateur et démonstration répétée. |

<a id="architecture"></a>
## 3. Architecture et connexions

```mermaid
flowchart TD
    S["CSV local à la racine"] -->|Montage en lecture seule| P["Service migration : Python"]
    P -->|"mongodb:27017"| M["Service mongodb : MongoDB 8.0"]
    M --> V["Volume mongodb_data"]
    H["Windows : contrôles Python et mongosh"] -->|"127.0.0.1:27019"| M
    classDef service fill:#e8f2ff,stroke:#3776ab,color:#17364d
    classDef stockage fill:#e5f7f2,stroke:#00897b,color:#17364d
    class P,H service
    class S,M,V stockage
```

| Élément | Configuration |
| --- | --- |
| Projet Compose principal | `migration-nosql` |
| Base / collection | `migration_nosql.sejours` |
| MongoDB depuis Windows | `127.0.0.1:27019` |
| MongoDB depuis le conteneur Python | `mongodb:27017` |
| Instance neuve isolée | `127.0.0.1:27020`, projet `migration-nosql-init-test` |
| Ancienne instance de pratique | Port `27018`, distinct du Compose principal |
| Image Python | `python:3.14-slim` dans le Dockerfile |
| Image MongoDB | `mongo:8.0` dans Compose |
| Dépendances Python | `pymongo==4.20.0` ; `dnspython==2.9.2` |

Le healthcheck vérifie la disponibilité de MongoDB. La réussite d’un `ping` ne prouve pas les autorisations de lecture ou d’écriture.

<a id="fichiers"></a>
## 4. Fichiers et responsabilités

| Fichier | Responsabilité |
| --- | --- |
| [demarrer.ps1](demarrer.ps1) | Demander les secrets, valider Compose, attendre MongoDB et lancer la migration. |
| [migration.py](migration.py) | Valider le CSV, convertir les valeurs, créer l’index, écrire par lots et vérifier l’effectif. |
| [verification_migration.py](verification_migration.py) | Comparer toutes les lignes converties aux documents et contrôler cinq types BSON. |
| [exercices_crud.py](exercices_crud.py) | Analyser le CSV et manipuler un document dans `sejours_test`. |
| [export_mongodb.py](export_mongodb.py) | Écrire les documents au format Extended JSON canonique. |
| [reimport_mongodb.py](reimport_mongodb.py) | Charger l’export dans une collection de test horodatée. |
| [verification_reimport.py](verification_reimport.py) | Comparer cette collection à `sejours`, par `_id` et effectifs. |
| [docker-compose.yml](docker-compose.yml) | Décrire les deux services, le réseau, les secrets transmis et les montages. |
| [compose.init-test.yml](compose.init-test.yml) | Démarrer une instance MongoDB isolée pour les essais sur volume neuf. |
| [mongo-init/01-users.js](mongo-init/01-users.js) | Créer les comptes applicatifs lors de la première initialisation. |
| [Dockerfile](Dockerfile) | Construire l’image Python et y copier le script de migration. |
| [requirements.txt](requirements.txt) | Fixer les versions des dépendances Python. |

Le CSV est fourni séparément par la mission. Les exports et les fichiers de secrets restent locaux, exclus du dépôt.

<a id="installation"></a>
## 5. Installation et lancement

### Prérequis

- Docker Desktop démarré avec les **conteneurs Linux** et Docker Compose disponible.
- Git pour cloner le dépôt privé avec un compte autorisé, ou une archive du dépôt extraite localement.
- Le fichier `healthcare_dataset.csv` fourni pour la mission.
- Python local pour les scripts de vérification, de CRUD, d’export et de réimport. La migration conteneurisée utilise le Python de l’image.
- Les fichiers [docker-compose.yml](docker-compose.yml), [Dockerfile](Dockerfile) et le dossier [mongo-init](mongo-init) conservés dans leur organisation d’origine.

### Récupérer le projet

Dans **PowerShell** :

```powershell
git clone https://github.com/wahid-nejjam/projet5-migration-mongodb.git
cd projet5-migration-mongodb
docker info
docker compose version
```

Placer ensuite le CSV à la **racine du dépôt**, à côté de `migration.py`. Ne pas le déplacer dans un dossier `data/` : le Compose actuel attend `./healthcare_dataset.csv`.

### Installer les dépendances des contrôles locaux

Dans le terminal Python utilisé pour les scripts :

```powershell
python -m pip install -r requirements.txt
```

Si JupyterLab est déjà utilisé, installer les dépendances dans son noyau avec `%pip install -r requirements.txt`. JupyterLab n’est pas une dépendance de l’image de migration ; les commandes `python ...` fonctionnent aussi depuis un terminal local correctement configuré.

### Lancer la migration

Depuis la racine du projet, dans **PowerShell** :

```powershell
.\demarrer.ps1
```

Le lanceur effectue les opérations suivantes :

1. Vérifier la présence du CSV.
2. Demander les mots de passe des trois comptes avec une saisie masquée.
3. Valider la configuration avec `docker compose config --quiet`.
4. Démarrer MongoDB et attendre son état healthy.
5. Construire l’image Python et exécuter la migration.
6. Retirer les variables de secrets de la session PowerShell dans `finally`.

Sur **volume neuf**, choisir et conserver les mots de passe. Sur **volume existant**, fournir les mots de passe actuels : changer les variables ne modifie pas les comptes déjà créés.

**Sortie attendue pour le fichier étudié :**

```text
Contrôle préalable du CSV : OK
Lignes validées : 55500
...
Lignes source traitées : 55500
Documents dans sejours : 55500
Vérification du nombre : OK
Migration avec Docker Compose : OK
```

La comparaison intégrale du contenu n’est pas exécutée par le lanceur : elle correspond à l’étape suivante.

<details>
<summary><strong>Si PowerShell bloque l’exécution du script</strong></summary>

Le contournement utilisé pendant le projet est limité au processus PowerShell courant :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\demarrer.ps1
```

Ce réglage disparaît à la fermeture du terminal et ne remplace pas les politiques imposées par une organisation.

</details>

<a id="executions"></a>
## 6. Exécutions et contrôles

### A1 · Vérifier le CSV sans écrire dans MongoDB

Depuis la racine, dans un **terminal Python local** :

```powershell
python -c "from migration import CHEMIN_CSV, verifier_csv; verifier_csv(CHEMIN_CSV)"
```

Ce contrôle exige les 15 colonnes attendues, refuse les champs vides et les conversions invalides, vérifie les montants finis et la chronologie des dates, et refuse un CSV sans données. Il conserve les doublons et les montants négatifs.

### A3 · Comparer tout le contenu et les types BSON

MongoDB doit rester démarré. Dans un **terminal Python local** :

```powershell
python verification_migration.py
```

Ou dans la **console Python de JupyterLab** :

```python
%run verification_migration.py
```

Saisir le mot de passe de `lecture_app` à l’invite. Le script utilise par défaut `127.0.0.1:27019` et affiche une progression tous les 5 000 documents.

```text
Documents vérifiés : 55500
Documents stockés : 55500
Documents absents ou différents : 0
Premières lignes en écart : []
Comparaison complète : OK
...
Contrôle des types BSON : OK
```

Les cinq champs contrôlés sont `Age`, `Room Number`, `Billing Amount`, `Date of Admission` et `Discharge Date`.

### A6 · Analyser le CSV et exécuter le CRUD

```powershell
python exercices_crud.py
```

Alternative JupyterLab : `%run exercices_crud.py`.

Ce script demande le mot de passe de `migration_app`, affiche les contrôles de qualité, puis crée, relit, modifie et supprime **`test_ligne_csv_2` dans `sejours_test`**. Il affiche un exemple de document source : réserver cet affichage aux données pédagogiques autorisées. L’exercice n’écrit pas dans la collection principale `sejours`.

### A6 · Examiner l’index

Ouvrir **mongosh** avec le compte de lecture, depuis PowerShell :

```powershell
docker exec -it migration-nosql-mongodb-1 mongosh --username lecture_app --authenticationDatabase migration_nosql
```

Puis, dans **mongosh** :

```javascript
use migration_nosql
db.sejours.getIndexes()

const premierSejour = db.sejours.findOne({}, {Name: 1, _id: 0});
const plan = db.sejours.find({Name: premierSejour.Name}).explain("executionStats");
printjson({
  documentsTrouves: plan.executionStats.nReturned,
  documentsExamines: plan.executionStats.totalDocsExamined,
  clesExaminees: plan.executionStats.totalKeysExamined
});
```

Cette commande suppose une collection déjà chargée. `idx_name` est un index **ascendant non unique** sur `Name`. Les compteurs dépendent de la valeur recherchée et de l’état présent de la base. Le résultat historique « 55 500 documents examinés puis 1 » concerne une recherche exacte ; aucune accélération temporelle globale n’est déduite.

### A2/A5 · Rejouer le même fichier

Relancer `.\demarrer.ps1`, puis `python verification_migration.py`. Le total doit rester stable pour le **même CSV inchangé**. L’identifiant par numéro de ligne ne constitue pas une synchronisation générale d’un CSV réordonné ou raccourci.

### A5 · Arrêter et observer le conteneur

Dans **PowerShell** :

```powershell
docker ps --filter "name=migration-nosql"
docker logs --tail 50 migration-nosql-mongodb-1
docker stop migration-nosql-mongodb-1
```

Ces commandes directes évitent de résoudre de nouveau les variables du fichier Compose, retirées par le lanceur après son exécution. Pour relancer toute la migration, reprendre `.\demarrer.ps1`.

<details>
<summary><strong>Vérifier la persistance sans recharger le CSV</strong></summary>

Ce test a été consigné pendant le projet. Pour le répéter, travailler sur le laboratoire prévu, conserver le volume et ne pas relancer la migration avant le premier comptage.

Avant le test, vérifier le montage :

```powershell
docker inspect migration-nosql-mongodb-1 --format '{{json .Mounts}}'
```

Le volume du projet principal doit être monté sur `/data/db`. Sur cette instance de laboratoire, arrêter et retirer **le conteneur uniquement** :

```powershell
docker stop migration-nosql-mongodb-1
docker rm migration-nosql-mongodb-1
```

Puis fournir les secrets actuels et recréer MongoDB seul :

```powershell
try {
    $comptesPersistance = @{
        MONGODB_ADMIN_PASSWORD = "admin_projet5"
        MONGODB_PASSWORD = "migration_app"
        MONGODB_READ_PASSWORD = "lecture_app"
    }
    foreach ($variablePersistance in $comptesPersistance.Keys) {
        $secretPersistance = Read-Host "Mot de passe de $($comptesPersistance[$variablePersistance])" -AsSecureString
        $valeurPersistance = [System.Net.NetworkCredential]::new("", $secretPersistance).Password
        Set-Item -Path "Env:$variablePersistance" -Value $valeurPersistance
    }
    docker compose config --quiet
    if ($LASTEXITCODE -ne 0) { throw "Configuration invalide" }
    docker compose up -d --wait mongodb
    if ($LASTEXITCODE -ne 0) { throw "MongoDB indisponible" }
}
finally {
    Remove-Item Env:MONGODB_ADMIN_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_READ_PASSWORD -ErrorAction SilentlyContinue
    Remove-Variable secretPersistance, valeurPersistance -ErrorAction SilentlyContinue
}
```

Se connecter en `lecture_app` et compter les documents **avant toute migration** avec la commande de la section 8. Le résultat attendu du laboratoire préparé est `55500`. Exécuter ensuite la comparaison complète.

Ne pas supprimer le volume ni utiliser `docker compose down -v` dans ce test. La persistance du volume n’est pas une sauvegarde indépendante.

</details>

<a id="dictionnaire"></a>
## 7. Dictionnaire des 15 champs

Les **15 champs source** restent présents sous leurs noms d’origine, auxquels s’ajoute `_id` : un document de `sejours` contient donc 16 champs dans le modèle décrit.

| Champ source / MongoDB | Signification | Type BSON | Règle appliquée |
| --- | --- | --- | --- |
| `Name` | Nom indiqué pour le séjour | `string` | Texte conservé ; aucun identifiant patient déduit. |
| `Age` | Âge indiqué | `int` | Conversion en entier. |
| `Gender` | Genre indiqué | `string` | Texte conservé. |
| `Blood Type` | Groupe sanguin indiqué | `string` | Texte conservé ; référentiel métier non validé. |
| `Medical Condition` | Affection indiquée | `string` | Texte conservé. |
| `Date of Admission` | Date d’admission | `date` | Source `YYYY-MM-DD`, conversion en date BSON. |
| `Doctor` | Médecin indiqué | `string` | Texte conservé. |
| `Hospital` | Établissement indiqué | `string` | Texte conservé. |
| `Insurance Provider` | Assureur indiqué | `string` | Texte conservé. |
| `Billing Amount` | Montant source | `decimal` | `Decimal128`, sans arrondi ajouté ; négatifs conservés. |
| `Room Number` | Numéro de chambre | `int` | Conversion en entier. |
| `Admission Type` | Type d’admission | `string` | Texte conservé. |
| `Discharge Date` | Date de sortie | `date` | Source `YYYY-MM-DD` ; sortie au moins égale à l’admission. |
| `Medication` | Médicament indiqué | `string` | Texte conservé. |
| `Test Results` | Résultat de test indiqué | `string` | Texte conservé, sans interprétation ajoutée. |

**Champ technique :** `_id` est une chaîne `healthcare_ligne_N`. La première ligne de données, après l’en-tête, donne `healthcare_ligne_2`.

### Choix de conservation

- **55 500 lignes conservées**, dont les **534 occurrences supplémentaires de doublons exacts**.
- **108 montants négatifs conservés**, faute de règle métier autorisant leur correction ou suppression. La devise n’est pas confirmée.
- Aucun nettoyage de casse ou d’espace ajouté aux textes stockés.
- Dates converties à partir d’une source sans heure ni fuseau ; la convention métier de fuseau reste à expliciter.
- Lots de **1 000** opérations `ReplaceOne` avec `upsert=True`.

La conversion et les types attendus n’équivalent pas à une validation clinique ou métier complète. Par exemple, la fonction actuelle ne vérifie pas une plage d’âge métier.

<a id="droits"></a>
## 8. Authentification et droits

| Compte | Base d’authentification | Rôle | Usage |
| --- | --- | --- | --- |
| `admin_projet5` | `admin` | `root` à l’initialisation | Administration du laboratoire. |
| `migration_app` | `migration_nosql` | `readWrite` | Migration, exercices et réimport. |
| `lecture_app` | `migration_nosql` | `read` | Comparaisons, lecture et export. |

Le rôle `readWrite` est large dans la base : il n’est pas limité à une seule collection ou à l’insertion.

### Lecture autorisée et écriture refusée

Depuis **PowerShell**, se connecter avec le compte lecteur :

```powershell
docker exec -it migration-nosql-mongodb-1 mongosh --username lecture_app --authenticationDatabase migration_nosql
```

Saisir le mot de passe à l’invite, puis exécuter dans **mongosh** :

```javascript
use migration_nosql
db.sejours.countDocuments({})

db.sejours.updateOne(
  {_id: {$exists: false}},
  {$set: {test_droit: true}},
  {upsert: false}
)
```

Résultats attendus : `55500` pour le comptage du fichier étudié et **`Unauthorized`** pour l’écriture. Le filtre ne correspond à aucun document et `upsert` est désactivé. Avec `migration_app`, l’opération avait été autorisée sans ajout ni modification (`matchedCount=0`, `modifiedCount=0`, `upsertedCount=0`).

Quitter mongosh avec `exit` avant de reprendre des commandes PowerShell.

### Secrets et portée de la sécurité

| Variable requise par Compose | Compte associé |
| --- | --- |
| `MONGODB_ADMIN_PASSWORD` | `admin_projet5` |
| `MONGODB_PASSWORD` | `migration_app` |
| `MONGODB_READ_PASSWORD` | `lecture_app` |

Les secrets sont saisis à l’exécution. Aucun mot de passe ne doit être commité. Le lanceur retire ses variables de la session à la fin ; elles restent accessibles dans la configuration des conteneurs aux personnes disposant des droits Docker.

Le port publié est lié à `127.0.0.1`. **TLS n’est pas configuré** dans le laboratoire décrit : authentification et chiffrement des échanges sont deux sujets distincts.

<a id="export"></a>
## 9. Export et réimport

Ces scripts locaux utilisent l’instance authentifiée **27019**. Les comptes `lecture_app` et `migration_app` doivent déjà exister dans `migration_nosql`.

```mermaid
flowchart TD
    A["Collection sejours"] --> B["export_mongodb.py"]
    B --> C["exports/sejours.jsonl"]
    C --> D["reimport_mongodb.py"]
    D --> E["Collection de test horodatée"]
    A --> F["verification_reimport.py"]
    E --> F
    F --> G{"Contenu et effectifs identiques ?"}
    G -->|Oui| H["Réimport fidèle"]
    G -->|Non| I["Erreur à diagnostiquer"]
```

Exécuter **une commande à la fois** dans un terminal Python local :

```powershell
python export_mongodb.py
python reimport_mongodb.py
python verification_reimport.py
```

Alternative dans la **console Python de JupyterLab** :

```python
%run export_mongodb.py
%run reimport_mongodb.py
%run verification_reimport.py
```

| Étape | Saisie demandée | Sortie et effet |
| --- | --- | --- |
| Export | Mot de passe de `lecture_app` | Écrit `exports/sejours.jsonl` ; un fichier existant est remplacé. |
| Réimport | Mot de passe de `migration_app` | Crée une collection distincte ; conserver son nom exact affiché. |
| Comparaison | Nom de cette collection, puis mot de passe de `lecture_app` | Compare les documents par `_id` et contrôle les effectifs. |

Le format **Extended JSON canonique** permet de conserver les types BSON lors du réimport. La comparaison porte sur `sejours` et la copie MongoDB ; elle doit se faire sans modification concurrente de la source.

Résultat consigné le **20/11/2026** :

```text
Collection : sejours_reimport_test_20261120_142848_149350
Documents source comparés : 55500
Documents dans la copie : 55500
Documents absents ou différents : 0
Réimportation fidèle : OK
```

Le nom de collection change à chaque exécution. Ce réimport local ne démontre pas à lui seul une restauration après perte du stockage.

<a id="tests"></a>
## 10. Instance neuve et tests négatifs

### Une instance de test distincte

| Paramètre | Valeur |
| --- | --- |
| Configuration | [compose.init-test.yml](compose.init-test.yml) |
| Projet Compose | `migration-nosql-init-test` |
| Accès Windows | `127.0.0.1:27020` |
| Volume déclaré | `mongodb_init_data`, distinct du volume principal |
| Initialisation | [mongo-init/01-users.js](mongo-init/01-users.js) |

Sur volume vide, l’image crée l’administrateur dans `admin`, puis le script crée les comptes applicatifs. **L’initialisation ne se rejoue pas sur un volume déjà initialisé.**

<details>
<summary><strong>Démarrer l’instance neuve dans PowerShell</strong></summary>

Docker Desktop doit être démarré. Depuis la racine du projet :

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
    if ($LASTEXITCODE -ne 0) { throw "Configuration de test invalide" }
    docker compose -f compose.init-test.yml up -d
    if ($LASTEXITCODE -ne 0) { throw "Demarrage du test echoue" }
}
finally {
    Remove-Item Env:MONGODB_ADMIN_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_READ_PASSWORD -ErrorAction SilentlyContinue
    Remove-Variable secretTest, valeurTest -ErrorAction SilentlyContinue
}

docker logs --tail 100 migration-nosql-init-test-mongodb-1
```

`up -d` confirme le lancement du conteneur, pas la fin de l’initialisation. Cette configuration n’a pas le healthcheck du Compose principal : attendre la disponibilité du serveur et vérifier les connexions.

</details>

<details>
<summary><strong>Migrer et comparer sur le port 27020</strong></summary>

La configuration de test ne contient que MongoDB. Pour lancer le script Python local sur cette instance, fournir explicitement ses paramètres. **Le défaut de `migration.py` reste l’ancien port 27018** : ne pas lancer ce script localement sans configurer sa cible.

Après disponibilité de l’instance de test, dans PowerShell avec les dépendances installées :

```powershell
try {
    $secretMigrationTest = Read-Host "Mot de passe de migration_app sur 27020" -AsSecureString
    $env:MONGODB_URI = "mongodb://127.0.0.1:27020/"
    $env:MONGODB_USER = "migration_app"
    $env:MONGODB_AUTH_SOURCE = "migration_nosql"
    $env:MONGODB_PASSWORD = [System.Net.NetworkCredential]::new("", $secretMigrationTest).Password
    $env:MONGODB_VERIFY_URI = "mongodb://127.0.0.1:27020/"

    python migration.py
    if ($LASTEXITCODE -ne 0) { throw "Migration de test echouee" }
    python verification_migration.py
    if ($LASTEXITCODE -ne 0) { throw "Comparaison de test echouee" }
}
finally {
    Remove-Item Env:MONGODB_URI -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_USER -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_AUTH_SOURCE -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_VERIFY_URI -ErrorAction SilentlyContinue
    Remove-Variable secretMigrationTest -ErrorAction SilentlyContinue
}
```

La comparaison demande le mot de passe de `lecture_app` de l’instance **27020**. Exécuter ce bloc dans un terminal de test dédié, sans paramètres MongoDB préexistants à conserver : il retire les variables indiquées à la fin.

Les scripts CRUD, export et réimport gardent leur cible locale **27019** ; ils ne lisent pas `MONGODB_VERIFY_URI`.

</details>

### Résultats consignés et portée des essais

| Essai | Résultat documenté | Portée |
| --- | --- | --- |
| Création des comptes sur volume neuf, 20/11 | Connexions et rôles confirmés | Configuration isolée sur 27020. |
| Lecture et refus d’écriture | Lecture possible, `Unauthorized` pour le lecteur | Test sans ajout ni modification de document. |
| Migration sur instance neuve | 55 500 lignes et documents ; comparaison sans écart ; types conformes | Ne pas confondre avec un nouvel essai du lanceur principal sur volume vierge. |
| Source avec `Age` vide, 21/11 | `ValueError` : `Ligne 2 : champ vide : Age` | CSV temporaire ; source d’origine conservée. |
| Attente BSON `Age=string` volontairement erronée | `RuntimeError` de types incorrects | Copie du code en mémoire ; aucun document ni fichier Python modifié. |

Les deux essais négatifs ne sont pas fournis comme scripts de test autonomes dans le dépôt. Leur résultat documenté n’est pas une couverture exhaustive de tous les cas invalides.

<a id="resultats"></a>
## 11. Résultats et preuves

| Indicateur | Résultat consigné | Interprétation |
| --- | --- | --- |
| Lignes source / documents | **55 500 / 55 500** | Toutes les occurrences sont conservées. |
| Occurrences supplémentaires de doublons | **534** | Signalées et conservées. |
| Montants négatifs | **108** | Conservés sans correction métier arbitraire. |
| Comparaison complète | **0 document absent ou différent** | Fidélité au document produit par `convertir_ligne`. |
| Types BSON contrôlés | **5 champs conformes** | Deux entiers, un decimal et deux dates. |
| Rejeu du même CSV | Total stable | Fichier inchangé uniquement. |
| Persistance | Données retrouvées après recréation du conteneur | Volume conservé ; pas de preuve de sauvegarde indépendante. |
| Droits | Lecture autorisée ; écriture lecteur refusée | Séparation `read` / `readWrite` testée. |
| Export / réimport | **55 500 documents ; 0 écart** | Copie distincte et types conservés. |
| Indexation | **55 500 puis 1 document examiné** | Recherche exacte testée, pas une mesure de temps. |
| Lancement principal, 21/11 | `demarrer.ps1` exécuté avec succès | Volume principal existant ; contrôle du nombre OK. |

Les résultats ci-dessus reprennent les exécutions déjà consignées dans le projet. Les programmes produisent leurs sorties à la demande ; aucun tableau de bord ou badge de CI ne recalcule automatiquement ces valeurs dans ce README.

### Traçabilité des fonctions

| Besoin / contrainte | Tâches | Preuve associée |
| --- | --- | --- |
| FP1 · Fidélité de la migration | A1, A2, A3 | Validation CSV, comptage et comparaison complète. |
| FP2 · Exploitation | A4, A5, A6, A7 | Accès, exécution, CRUD, index, export et documentation. |
| FC1 · Qualité | A1, A3 | Refus de source invalide et contrôles BSON. |
| FC2 · Accès | A4, A7 | Rôles, tests d’autorisation et exclusion des secrets. |
| FC3 · Portabilité | A5 | Images, réseau, montages et volume. |
| FC4 · Reproductibilité | A2, A5, A7 | Upsert, lanceur et versionnement. |
| FC5 · Cloud | Étude documentaire | Comparaison des options ; aucun déploiement local transformé en preuve cloud. |
| A8 · Diagnostic | Transversal | Chemins, interpréteurs, ports, erreurs d’éditeur et connexions à contrôler. |

<a id="limites"></a>
## 12. Limites et évolutions

| Sujet | Limite actuelle | Travail complémentaire |
| --- | --- | --- |
| Changement du CSV | L’identifiant dépend de la position de la ligne. | Définir une stratégie métier pour corrections, suppressions et réordonnancements. |
| Validation en deux passes | Le fichier est relu après validation. | Garantir l’immuabilité de la source pendant le traitement. |
| Écritures par lots | Une panne peut laisser des lots déjà écrits. | Concevoir une stratégie de reprise et de publication des résultats. |
| Comparaison | Réutilisation de `convertir_ligne`. | Compléter par des tests indépendants des règles métier. |
| Sécurité | TLS absent ; secrets visibles aux personnes ayant les droits Docker. | Préparer chiffrement, gestion des secrets et habilitations d’exploitation. |
| Sauvegarde | Volume persistant et réimport local. | Sauvegarde indépendante et restauration après incident à tester. |
| Performance | Travail de lecture réduit pour une requête testée. | Mesurer durée, latence, débit, ressources et charge. |
| Scalabilité | Une instance MongoDB locale. | Étudier les besoins avant réplication ou sharding ; Docker seul n’en démontre pas la mise en place. |
| Installation neuve | Configuration de test isolée validée ; lancement principal validé sur volume existant. | Répéter le parcours principal définitif sur une instance vierge isolée. |

### Perspective AWS

La mission demande des **recherches**, sans déploiement cloud à réaliser dans cette étape. Cette étude est à discuter avec le mentor et n’est pas évaluée comme un déploiement dans le cadre décrit.

| Option | Rôle à étudier | Point de décision |
| --- | --- | --- |
| Amazon S3 | Stocker des fichiers sources et exports. | Accès, conservation et coûts. |
| Amazon DocumentDB | Service documentaire avec compatibilité MongoDB. | Tester les opérations et comportements utilisés. |
| Amazon ECS | Exécuter les conteneurs. | Concevoir le stockage, la disponibilité et la reprise. |
| Amazon RDS | Service de bases relationnelles. | La formulation « RDS pour MongoDB » du scénario ne correspond pas à un moteur MongoDB proposé par RDS. |

Les coûts dépendent notamment de la région, du calcul, du stockage, des I/O, des sauvegardes et des transferts. Aucun prix ni déploiement AWS n’est présenté comme validé.

Sources officielles pour poursuivre l’étude : [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html), [différences DocumentDB / MongoDB](https://docs.aws.amazon.com/documentdb/latest/devguide/functional-differences.html), [stockage des tâches ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_data_volumes.html).

<a id="remise"></a>
## 13. Préparation de la remise

### Versionnement

Avant un commit, examiner les différences et les fichiers effectivement suivis :

```powershell
git status -sb
git diff --check
git diff -- README.md
git ls-files
```

Après revue de la documentation :

```powershell
git add -- README.md
git diff --cached --check
git commit -m "Documentation du workflow et des executions du projet 5"
git push origin main
```

Adapter la branche si le travail est réalisé sur une branche dédiée. Ne pas ajouter le CSV, les exports ou des secrets. Le dépôt privé nécessite un accès autorisé pour l’évaluateur.

### Livrables et soutenance

- [ ] Lien GitHub des scripts accessible à l’évaluateur.
- [ ] README à jour et cohérent avec les scripts de la révision retenue.
- [ ] Copie du fichier Compose pour la remise, avec ses fichiers associés disponibles dans le dépôt.
- [ ] Présentation : contexte, démarche, architecture, choix, preuves et limites.
- [ ] Dossier ZIP et fichiers nommés selon les consignes OpenClassrooms.
- [ ] Fiche officielle d’autoévaluation complétée et discutée avec le mentor.
- [ ] Démonstration locale répétée ; présentation de 15 minutes visée, puis discussion et débrief.
- [ ] Résultats réels de la nouvelle exécution relevés ; portée de chaque preuve expliquée.

Le README décrit le fonctionnement et les résultats du laboratoire. La préparation de la remise et les conditions de production restent des étapes distinctes.

<div align="center">

**NEJJAM Wahid** · Projet 5 · Migration et exploitation de données avec MongoDB

[Revenir au sommaire](#sommaire)

</div>
