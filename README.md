<div align="center">

# P05 · Migration CSV vers MongoDB

### Maintenez et documentez un système de stockage des données sécurisé et performant

![Data et DevOps : migration CSV vers MongoDB, Python, MongoDB, Docker, Git et perspective AWS](docs/visuels/banniere-data-devops.webp)

**NEJJAM Wahid** · Data Engineering · OpenClassrooms

**Cahier des charges · Analyse fonctionnelle · Planning · Coût · Réalisation**

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-8.0-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-Lancement-17364D?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-Versionnement-F05032?style=for-the-badge&logo=git&logoColor=white)
![AWS étude](https://img.shields.io/badge/AWS-%C3%89tude_documentaire-FF9900?style=for-the-badge)

**Valider la source · Migrer les séjours · Prouver la fidélité · Maîtriser les accès**

</div>

[![Maintenez et documentez un système de stockage des données sécurisé et performant](docs/visuels/tableau-01.svg)](docs/visuels/tableau-01.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Volume source | Documents stockés | Comparaison complète | Champs source |
| :---: | :---: | :---: | :---: |
| **55 500 lignes** | **55 500 documents** | **0 écart** | **15 champs** |

</details>

> Résultats consignés lors des exécutions des **20 et 21 novembre 2026**. Les badges décrivent les technologies : ils ne représentent pas une exécution automatique de tests. Les commandes ci-dessous permettent de reproduire les opérations et de contrôler leurs nouveaux résultats.

> **Confidentialité — portfolio Data Engineer :** ce dépôt contient les scripts, les schémas, les résultats agrégés et la documentation technique. Les données médicales sources, les exports contenant des séjours individuels, les sauvegardes et les secrets sont exclus. L'exécution et les tests doivent rester dans un environnement local autorisé ; le prototype n'est pas une solution médicale de production. Les visuels et résultats historiques décrivent la version de soutenance d'origine.

**Déjà prêt à lancer ?** Depuis la racine du dépôt, après avoir suivi les [prérequis](#installation), exécuter dans PowerShell :

```powershell
.\demarrer.ps1
python verification_migration.py
```

La première commande demande les secrets de lancement ; la seconde demande celui du compte lecteur et contrôle le contenu.

## Sommaire

[![Sommaire du dossier projet](docs/visuels/tableau-02.svg)](docs/visuels/tableau-02.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Partie | Accès direct |
| --- | --- |
| [1. Contexte et cahier des charges](#cahier-des-charges) | Périmètre, livrables, exigences et recette. |
| [2. Analyse fonctionnelle](#analyse-fonctionnelle) | Bête à cornes, pieuvre, hiérarchisation, SADT et FAST A1 à A8. |
| [3. Planning et coûts prévisionnels](#planning) | Tableau unique, histogrammes et chemin critique ; 40 + 40 h comparées au professionnel. |
| [4. Travaux et exécutions](#travaux) | [Workflow](#workflow), [architecture](#architecture), [fichiers](#fichiers), [installation](#installation), [commandes](#executions), [dictionnaire](#dictionnaire), [droits](#droits), [export](#export), [tests](#tests). |
| [5. Bilan et perspectives](#bilan) | [Résultats](#resultats), [traçabilité](#tracabilite), [limites](#limites), [AWS](#etude-aws) et [remise](#remise). |

</details>

[Besoin](#cahier-des-charges) · [Analyse fonctionnelle](#analyse-fonctionnelle) · [Planning et coûts](#planning) · [Travaux](#travaux) · [Bilan](#bilan) · [Dashboard](#dashboard)

<a id="besoin"></a>
<a id="cahier-des-charges"></a>
## 1. Contexte et cahier des charges

### 1.1 Contexte et demande de Boris

Dans le scénario OpenClassrooms, **DataSoluTech** fournit des solutions de gestion et d’analyse de données. Un client rencontre des difficultés de scalabilité dans ses traitements quotidiens. **Boris**, chef de projet, confie au stagiaire Data Engineer la migration d’un CSV de séjours médicaux vers MongoDB, sa conteneurisation et une recherche sur les options AWS.

Ce cahier des charges reformule la mission et précise la recette du prototype. Les critères proposés ci-dessous ne constituent pas une validation contractuelle du client. Source : dossier de mission et consignes de livrables et de soutenance fournis dans le projet.

### 1.2 Périmètre, acteurs et livrables

[![1.2 Périmètre, acteurs et livrables](docs/visuels/tableau-03.svg)](docs/visuels/tableau-03.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Élément | Définition |
| --- | --- |
| Demandeur et relecteur | Boris, chef de projet DataSoluTech, avant présentation au client. |
| Réalisation | NEJJAM Wahid, dans le rôle de stagiaire Data Engineer. |
| Utilisateurs | Équipe data et opérateurs autorisés, avec des droits distincts. |
| Entrée | `healthcare_dataset.csv`, fourni séparément : 15 colonnes, 55 500 lignes dans le fichier étudié. |
| Sortie principale | Documents typés dans `migration_nosql.sejours`, contrôles et procédures d’exploitation. |
| Grain | Un document par ligne de séjour, avec les 15 champs source et `_id`. Le nom ne définit pas un patient unique. |
| Réalisation locale | Validation, migration, comparaison, rôles, Docker, CRUD, index, export et réimport de test. |
| Étude documentaire | Comparaison des options AWS, sans déploiement réalisé. |
| Travaux complémentaires | TLS, sauvegarde indépendante, reprise après incident et tests de charge. |

</details>

**Livrables exigés :** lien du dépôt GitHub des scripts, README détaillé, fichier `docker-compose.yml` et présentation. Le dépôt contient les fichiers nécessaires au fonctionnement de Compose. Lors de la remise du projet, le dépôt était privé et l’accès devait être accordé à l’évaluateur.

### 1.3 Exigences et recette

[![1.3 Exigences et recette](docs/visuels/tableau-04.svg)](docs/visuels/tableau-04.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Réf. | Exigence | Critère de validation | Moyen de preuve / portée |
| --- | --- | --- | --- |
| E01 / FP1 | Migrer fidèlement les séjours | 55 500 documents pour la source étudiée, aucun document absent ou différent | [Comparaison complète](#executions). |
| E02 / FC1 | Refuser une source techniquement invalide | En-tête attendu, champs renseignés, conversions valides, montants finis, dates cohérentes | `verifier_csv` avant la connexion du script ; exemple `Age` vide refusé. |
| E03 / FC1 | Conserver les types utiles | Deux entiers, deux dates et un Decimal128 ; textes conservés | [Dictionnaire](#dictionnaire) et contrôle des cinq champs BSON. |
| E04 / FP2 | Permettre l’exploitation | CRUD sur collection de test, index non unique, export typé et réimport fidèle | [Exécutions](#executions) et [export / réimport](#export). |
| E05 / FC2 | Différencier les accès | Administration, `readWrite`, `read` ; lecture autorisée et écriture lecteur refusée | [Rôles et essais](#droits). TLS reste à préparer. |
| E06 / FC3 | Conteneuriser la migration et MongoDB | Deux services, source en lecture seule, attente MongoDB et volume persistant | [Architecture](#architecture), Compose et contrôle de persistance. |
| E07 / FC4 | Reproduire le même traitement | Même CSV inchangé : effectif stable et contenu conforme après relance | Identifiant de ligne et upsert. Ne couvre pas un CSV réordonné ou raccourci. |
| E08 / FC4 | Transmettre et versionner | Procédure, schéma, rôles, dépendances et commandes consultables | README et scripts GitHub, données et secrets exclus. |
| E09 / FC5 | Étudier les options AWS | Expliquer le rôle, les avantages et les limites de S3, ECS, DocumentDB et RDS | [Étude AWS](#etude-aws). Corriger la formulation « RDS pour MongoDB ». |
| E10 | Préparer la soutenance | Contexte, choix, schémas, architecture et démonstration locale en 15 minutes | Support principal, puis 10 minutes de discussion et 5 de débrief. |

</details>

### 1.4 Règles de décision

La recette distingue le résultat attendu, la preuve consignée et le résultat d’une nouvelle exécution. Les 534 occurrences supplémentaires de doublons et les 108 montants négatifs restent conservés, faute de règle métier autorisant leur suppression. Aucun seuil de latence, débit, disponibilité ou budget cloud n’a été fixé : ces sujets restent à cadrer, sans résultat de performance inventé.

<a id="analyse-fonctionnelle"></a>
## 2. Analyse fonctionnelle

> Les schémas conservent la présentation visuelle du PowerPoint. Cliquer sur un schéma pour l’ouvrir en grand format. Les tableaux associés restent disponibles pour la lecture et la recherche.

### 2.1 Bête à cornes : expression du besoin

[![Bête à cornes du projet : mammouth, bénéficiaires, données et finalité](docs/visuels/bete-a-cornes.webp)](docs/visuels/bete-a-cornes.webp)

[![2.1 Bête à cornes : expression du besoin](docs/visuels/tableau-05.svg)](docs/visuels/tableau-05.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Question | Réponse |
| --- | --- |
| À qui le système rend-il service ? | À Boris et à l’équipe data de DataSoluTech, pour préparer la réponse au client. |
| Sur quoi agit-il ? | Sur les données de séjours contenues dans le CSV et leur représentation dans MongoDB. |
| Dans quel but ? | Migrer fidèlement les séjours et permettre leur exploitation avec des accès maîtrisés et une procédure reproductible. |

</details>

### 2.2 Pieuvre : interactions et fonctions de service

[![Diagramme de pieuvre : FP1 et FP2 en bleu, contraintes FC1 à FC5 en vert](docs/visuels/pieuvre.webp)](docs/visuels/pieuvre.webp)

Les traits représentent les interactions, pas l’ordre d’exécution. **FP1** relie le CSV aux données MongoDB à travers le système. **FP2** relie les données MongoDB à Boris et à l’équipe data. Les **FC** expriment les contraintes imposées au système.

[![2.2 Pieuvre : interactions et fonctions de service](docs/visuels/tableau-06.svg)](docs/visuels/tableau-06.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Code | Fonction ou contrainte |
| --- | --- |
| FP1 | Migrer fidèlement les données du CSV vers MongoDB. |
| FP2 | Permettre à Boris et à l’équipe data d’exploiter les données MongoDB. |
| FC1 | Respecter les règles de qualité technique et contrôler les types. |
| FC2 | Maîtriser les accès selon les responsabilités. |
| FC3 | Assurer la portabilité de l’environnement et la persistance des données. |
| FC4 | Documenter, versionner et reproduire l’exécution. |
| FC5 | Étudier la compatibilité, le coût et l’exploitation des options cloud. |

</details>

[![Contraintes FC1 à FC5 et critères de validation](docs/visuels/contraintes.webp)](docs/visuels/contraintes.webp)

### 2.3 Hiérarchisation proposée, pondération de 1 à 3

[![Matrice de hiérarchisation des fonctions, pondération de 1 à 3](docs/visuels/hierarchisation-matrice.webp)](docs/visuels/hierarchisation-matrice.webp)

Chaque paire indique la fonction privilégiée et l’intensité de la préférence : **1 légère, 2 nette, 3 forte**. Cette pondération est une proposition d’analyse, à discuter avec Boris. Une contrainte reste obligatoire même si elle obtient zéro point.

[![2.3 Hiérarchisation proposée, pondération de 1 à 3](docs/visuels/tableau-07.svg)](docs/visuels/tableau-07.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction | FP2 | FC1 | FC2 | FC3 | FC4 | FC5 |
| --- | --- | --- | --- | --- | --- | --- |
| FP1 | FP1 · 2 | FP1 · 2 | FP1 · 1 | FP1 · 3 | FP1 · 3 | FP1 · 3 |
| FP2 | — | FC1 · 1 | FC2 · 2 | FP2 · 1 | FP2 · 2 | FP2 · 2 |
| FC1 | — | — | FC2 · 1 | FC1 · 2 | FC1 · 2 | FC1 · 3 |
| FC2 | — | — | — | FC2 · 2 | FC2 · 3 | FC2 · 3 |
| FC3 | — | — | — | — | FC3 · 1 | FC3 · 2 |
| FC4 | — | — | — | — | — | FC4 · 1 |

</details>

[![Classement des fonctions et graphique des points, total 42 points](docs/visuels/hierarchisation-classement.webp)](docs/visuels/hierarchisation-classement.webp)

[![2.3 Hiérarchisation proposée, pondération de 1 à 3](docs/visuels/tableau-08.svg)](docs/visuels/tableau-08.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Rang | Fonction | Points | Part du total |
| --- | --- | ---: | ---: |
| 1 | FP1 · Migration | 14 | 33,33 % |
| 2 | FC2 · Accès | 11 | 26,19 % |
| 3 | FC1 · Qualité | 8 | 19,05 % |
| 4 | FP2 · Exploitation | 5 | 11,90 % |
| 5 | FC3 · Portabilité | 3 | 7,14 % |
| 6 | FC4 · Reproductibilité | 1 | 2,38 % |
| 7 | FC5 · Étude cloud | 0 | 0,00 % |
| | **Total** | **42** | **100,00 %** |

</details>

### 2.4 SADT : vue globale A0

[![SADT A0 avec entrées, contrôles, moyens et sorties](docs/visuels/sadt.webp)](docs/visuels/sadt.webp)

L’étude documentaire AWS relève de FC5 et accompagne la mission. Elle n’est pas une étape du traitement local A0. Le diagramme distingue les données transformées, les règles qui encadrent la transformation et les moyens employés.

### 2.5 FAST général : du besoin aux moyens

[![FAST général : FP1 et FP2, fonctions techniques A1 à A7 et solutions](docs/visuels/fast-general.webp)](docs/visuels/fast-general.webp)

Le FAST se lit du **but** vers les fonctions techniques en demandant « Comment ? », et en sens inverse en demandant « Dans quel but ? ». Il complète le [workflow chronologique](#workflow).

[![2.5 FAST général : du besoin aux moyens](docs/visuels/tableau-09.svg)](docs/visuels/tableau-09.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Besoin | Fonction technique | Moyens principaux |
| --- | --- | --- |
| FP1 | A1 · Préparer et valider | CSV et contrôles Python. |
| FP1 | A2 · Convertir et migrer | Types BSON, identifiant de ligne et upsert. |
| FP1 | A3 · Prouver la fidélité | Comparaison intégrale et contrôle `$type`. |
| FP2 | A4 · Maîtriser les accès | Comptes, rôles et essais d’autorisation. |
| FP2 | A5 · Reproduire et conserver | Compose, PowerShell et volume persistant. |
| FP2 | A6 · Exploiter et restituer | CRUD, index et Extended JSON. |
| FP2 | A7 · Documenter et transmettre | README, Git et dépôt GitHub. |
| Transversal | A8 · Diagnostiquer les incidents | Interpréteurs, syntaxe, ports, ressources et connexions. |

</details>

### 2.6 FAST détaillés A1 à A8

Chaque volet associe le schéma FAST et son tableau de fonctions techniques. Les résultats historiques sont regroupés dans le [bilan](#resultats), avec leurs limites.

<details>
<summary><strong>A1 · Préparer et valider les données</strong></summary>

[![FAST A1 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a1.webp)](docs/visuels/fast-a1.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-10.svg)](docs/visuels/tableau-10.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT1.1 Situer les fichiers et les outils | Path et dossier du script ; JupyterLab, %run |
| FT1.2 Lire et profiler le CSV | DictReader, utf-8-sig ; Vides et doublons |
| FT1.3 Contrôler nombres et dates | int, Decimal, strptime ; Ordre des dates |
| FT1.4 Conserver les valeurs source | 534 doublons conservés ; 108 montants négatifs |
| FT1.5 Refuser un CSV invalide | verifier_csv avant connexion ; Age vide : refus |

</details>

</details>

<details>
<summary><strong>A2 · Convertir et migrer fidèlement</strong></summary>

[![FAST A2 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a2.webp)](docs/visuels/fast-a2.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-11.svg)](docs/visuels/tableau-11.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT2.1 Structurer le traitement | main, convertir_ligne ; Garde __name__ |
| FT2.2 Conserver le grain séjour | Un document par ligne ; 15 champs source |
| FT2.3 Convertir les valeurs | Entiers, Decimal128 ; Dates BSON |
| FT2.4 Identifier et charger par lots | Identifiant de ligne stable ; Upsert par lots de 1 000 |
| FT2.5 Rejouer la configuration | idx_name dans main ; Compilation du script |

</details>

</details>

<details>
<summary><strong>A3 · Prouver la fidélité et les types</strong></summary>

[![FAST A3 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a3.webp)](docs/visuels/fast-a3.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-12.svg)](docs/visuels/tableau-12.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT3.1 Comparer chaque document | Relecture du CSV ; find_one par _id |
| FT3.2 Réconcilier les compteurs | Lignes, documents stockés ; et documents comparés |
| FT3.3 Vérifier les types BSON | Agrégation $type ; RuntimeError si incohérence |
| FT3.4 Tester un refus de type | Attente Age=string ; Code testé en mémoire |
| FT3.5 Garder la connexion ouverte | Curseur lu dans le bloc ; with MongoClient |

</details>

</details>

<details>
<summary><strong>A4 · Maîtriser les accès à MongoDB</strong></summary>

[![FAST A4 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a4.webp)](docs/visuels/fast-a4.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-13.svg)](docs/visuels/tableau-13.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT4.1 Séparer les responsabilités | Administrateur dans admin ; Applications dans la base |
| FT4.2 Authentifier les connexions | --auth, authSource ; getpass et variables |
| FT4.3 Limiter les opérations | migration_app : readWrite ; lecture_app : read |
| FT4.4 Initialiser un volume neuf | 01-users.js ; Compose de test neuf |
| FT4.5 Tester les autorisations | Lecture autorisée ; Écriture du lecteur refusée |

</details>

</details>

<details>
<summary><strong>A5 · Reproduire et conserver l’exécution</strong></summary>

[![FAST A5 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a5.webp)](docs/visuels/fast-a5.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-14.svg)](docs/visuels/tableau-14.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT5.1 Décrire les dépendances | Dépendances et Dockerfile ; .dockerignore restrictif |
| FT5.2 Relier données et services | CSV en lecture seule ; réseau et ports distincts |
| FT5.3 Attendre puis exécuter | healthcheck, depends_on ; logs et code de sortie |
| FT5.4 Conserver les documents | Volume mongodb_data ; recréation sans migration |
| FT5.5 Automatiser le lancement | demarrer.ps1, contrôles ; secrets retirés en finally |

</details>

</details>

<details>
<summary><strong>A6 · Exploiter, indexer et restituer</strong></summary>

[![FAST A6 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a6.webp)](docs/visuels/fast-a6.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-15.svg)](docs/visuels/tableau-15.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT6.1 Manipuler un document de test | Créer, lire, modifier ; Supprimer le document test |
| FT6.2 Réduire les lectures testées | idx_name sur Name ; explain / executionStats |
| FT6.3 Exporter sans perdre les types | export_mongodb.py ; Extended JSON canonique |
| FT6.4 Réimporter dans une copie | Copie horodatée distincte ; insert_many par lots |
| FT6.5 Prouver le réimport fidèle | Comparer par _id ; Vérifier toutes les valeurs |

</details>

</details>

<details>
<summary><strong>A7 · Documenter, tracer et transmettre</strong></summary>

[![FAST A7 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a7.webp)](docs/visuels/fast-a7.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-16.svg)](docs/visuels/tableau-16.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT7.1 Documenter les procédures | README : procédures ; Contrôles et limites |
| FT7.2 Exclure données et secrets | .gitignore, git ls-files ; CSV et exports exclus |
| FT7.3 Contrôler et enregistrer | Diff, commits et état Git ; Contrôle des espaces |
| FT7.4 Rechercher des secrets ciblés | Scan ciblé de l’historique ; 31 versions, 0 suspecte |
| FT7.5 Transmettre le dépôt privé | GCM, origin et push ; main suit origin/main |

</details>

</details>

<details>
<summary><strong>A8 · Diagnostiquer et corriger les incidents</strong></summary>

[![FAST A8 : fonctions et solutions techniques conservées du PowerPoint](docs/visuels/fast-a8.webp)](docs/visuels/fast-a8.webp)

[![2.6 FAST détaillés A1 à A8](docs/visuels/tableau-17.svg)](docs/visuels/tableau-17.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction technique | Solutions et contrôles |
| --- | --- |
| FT8.1 Identifier le bon interpréteur | PowerShell, Python ; Et mongosh distincts |
| FT8.2 Corriger la syntaxe | compile et ParseFile ; Indentation et placement |
| FT8.3 Corriger l’environnement | Image, ports et accès ; RemoteSigned local |
| FT8.4 Réconcilier éditeur et disque | Recharger depuis le disque ; Vérifier le diff |
| FT8.5 Rétablir ressources et accès | Curseur dans with ; PATH Git et relance GCM |

</details>

</details>

### 2.7 Traçabilité du journal vers les fonctions

Le journal historique comprend 68 pages et 62 sections. Il conserve aussi d’anciens états : la configuration de référence décrite ici est `migration_nosql.sejours`, avec identifiants de ligne et Decimal128. Un ancien kit basé sur `projet5_sante.admissions`, SHA-256 et montants arrondis ne doit pas être utilisé pour reproduire cette version.

[![2.7 Traçabilité du journal vers les fonctions](docs/visuels/tableau-18.svg)](docs/visuels/tableau-18.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Fonction | Sections du journal |
| --- | --- |
| A1 · Données | 1–8, 46–47 |
| A2 · Migration | 12–14, 20 |
| A3 · Fidélité | 15–17, 31, 37, 44–45, 52, 59 |
| A4 · Accès | 32–36, 42–43 |
| A5 · Exécution | 24–30, 49–50, 54–56 |
| A6 · Exploitation | 9–11, 18–19, 21–23, 41, 58 |
| A7 · Transmission | 38–40, 48, 51, 53, 57, 60–62 |
| A8 · Diagnostic | Transversal aux incidents des sections précédentes. |

</details>

Le journal est une pièce de travail conservée séparément, pas un fichier annoncé comme présent dans ce dépôt. La correspondance entre FP, FC, tâches et preuves figure aussi dans le [bilan de traçabilité](#tracabilite).

<a id="planning"></a>
<a id="cout"></a>
## 3. Planning et coûts prévisionnels comparés

**Même périmètre et mêmes livrables : 40 h de formation + 40 h personnelles pour le scénario étudiant, contre 35 h estimées pour un professionnel maîtrisant déjà les outils.** Les charges et les coûts sont regroupés dans le tableau ci-dessous.

### 3.1 Tableau unique de pilotage

[![3.1 Tableau unique de pilotage](docs/visuels/tableau-19.svg)](docs/visuels/tableau-19.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Lot et travaux | Prédécesseur retenu | Formation | Personnel | Total étudiant | Professionnel | Valeur théorique étudiant | Coût professionnel HT |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P1 · Cadrage, cahier des charges, analyse fonctionnelle et profilage | — | 8 h | 7 h | 15 h | 5 h | 1 500 € | 500 € |
| P2 · Migration Python et Docker | P1 | 12 h | 12 h | 24 h | 11 h | 2 400 € | 1 100 € |
| P3 · Tests, contrôles et documentation | P2 | 10 h | 9 h | 19 h | 10 h | 1 900 € | 1 000 € |
| P4 · Recherches AWS | P3, ordre retenu à une ressource | 3 h | 4 h | 7 h | 3 h | 700 € | 300 € |
| P5 · Support, remise et répétition | P3 et P4 | 7 h | 8 h | 15 h | 6 h | 1 500 € | 600 € |
| **TOTAL** | **P1–P2–P3–P4–P5** | **40 h** | **40 h** | **80 h** | **35 h** | **8 000 €** | **3 500 € HT** |

</details>

### 3.2 Histogrammes et chemin critique

[![Comparaison des charges et des coûts par lot, puis planning avec chemin critique étudiant et professionnel](docs/visuels/pilotage-planning-couts.png)](docs/visuels/pilotage-planning-couts.png)

**Lecture du chemin critique :** pour le planning retenu à une seule personne, les lots se succèdent **P1–P2–P3–P4–P5**, sans chevauchement ni marge prévue entre eux. Le chemin critique du planning ainsi ordonnancé totalise **80 h étudiant** et **35 h professionnel**. Le placement de P4 après P3 est une contrainte d’organisation retenue, pas une dépendance technique : les recherches AWS pourraient commencer après le cadrage, sans faire disparaître leurs heures de travail.

Les barres du planning représentent des heures de travail cumulées, pas des dates calendaires. Les jalons étudiants sont h 15, 39, 58, 65 et 80 ; les jalons professionnels h 5, 16, 26, 29 et 35. À capacité commune de 7 h/jour, les charges équivalent à **11,43 journées étudiant** (12 jours entamés) et **5 journées professionnelles**. Les disponibilités réelles de formation et de travail personnel déterminent les dates de réalisation.

### 3.3 Hypothèses de lecture et de coût

Les 40 h de formation ne sont pas 40 h d’entretien individuel avec le mentor. La répartition 40 + 40 est prévisionnelle ; elle comprend l’apprentissage, la recherche de solutions et les corrections. Les 35 h du professionnel sont une estimation pour ce projet, avec un environnement disponible et les outils déjà maîtrisés. Les tests et les livrables restent exigés dans les deux scénarios.

Le taux de référence commun est **700 € HT par journée de 7 h, soit 100 €/h**. Le coût professionnel estimé est **35 h × 100 € HT = 3 500 € HT**. Les **8 000 €** correspondent uniquement à la valorisation théorique des 80 h étudiantes au même taux : ce ne sont ni des frais de formation, ni une rémunération, ni une facture au client.

L’écart prévisionnel est de **45 h**, soit **56,25 %** de charge en moins dans le scénario professionnel et un rapport de charges d’environ **2,29**. Les **4 500 €** de différence arithmétique au taux commun ne constituent pas une économie réelle démontrée. Les temps n’ayant pas été chronométrés, aucun écart prévu/réalisé n’est calculé.

Les montants excluent l’infrastructure, les licences éventuelles, les frais et un déploiement AWS. TLS, sauvegarde indépendante, reprise après incident et tests de charge demandent un cadrage et un chiffrage complémentaires. L’étude AWS reste documentaire. Aucun coût réel de formation, montant TTC ou tarif cloud n’est déduit de ces hypothèses.


<a id="travaux"></a>
## 4. Travaux réalisés et procédures d’exécution

Cette partie décrit les scripts présents dans le dépôt, leurs commandes et les résultats à contrôler. Les opérations restent distinctes : le lanceur automatise la migration, tandis que les vérifications, les exercices et les exports se déclenchent séparément. Les preuves historiques et les travaux complémentaires sont regroupés dans le [bilan](#bilan).


<a id="workflow"></a>
### 4.1 Workflow de toutes les tâches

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

#### Tableau des tâches et des exécutions

**Repères :** A1 préparation, A2 migration, A3 preuves, A4 accès, A5 environnement, A6 exploitation, A7 documentation. **A8** couvre le diagnostic transversal des erreurs.

[![Tableau des tâches et des exécutions](docs/visuels/tableau-20.svg)](docs/visuels/tableau-20.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Ordre | Tâche | Où / avec quoi | Résultat à contrôler |
| --- | --- | --- | --- |
| 1 · A7 | Récupérer les scripts | Git : `git clone`, puis `git status -sb` | Dépôt accessible et révision connue. |
| 2 · A5 | Préparer Docker et les dépendances locales | PowerShell : `docker info`, `docker compose version`, `python -m pip install -r requirements.txt` | Moteur disponible ; interpréteur local prêt pour les contrôles. |
| 3 · A1 | Placer le CSV à la racine | Fichier local `healthcare_dataset.csv` | Source présente, sans l’ajouter à Git. |
| 4 · A1 | Valider la source seule | `verifier_csv` dans [migration.py](migration.py) ; [commande de validation](#executions) | 15 colonnes et 55 500 lignes valides pour le fichier étudié. |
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
| 17 · A1/A3 | Vérifier les refus attendus | CSV temporaire avec `Age` vide ; attente BSON incorrecte dans une copie en mémoire | Erreurs bloquantes documentées dans les [tests négatifs](#tests). |
| 18 · A7 | Enregistrer le travail | `git diff --check`, revue des fichiers, commit et push | Code et documentation versionnés ; données et secrets exclus. |
| 19 · Étude | Comparer les options AWS | Recherche documentaire et échanges avec le mentor | Utilité, limites et critères de coût explicités ; aucun déploiement annoncé. |
| 20 · A7 | Préparer la remise et l’oral | README, lien GitHub, Compose, présentation et autoévaluation | Fichiers cohérents, accès évaluateur et démonstration répétée. |

</details>

<a id="architecture"></a>
### 4.2 Architecture et connexions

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

[![4.2 Architecture et connexions](docs/visuels/tableau-21.svg)](docs/visuels/tableau-21.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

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

</details>

Le healthcheck vérifie la disponibilité de MongoDB. La réussite d’un `ping` ne prouve pas les autorisations de lecture ou d’écriture.

<a id="fichiers"></a>
### 4.3 Fichiers et responsabilités

[![4.3 Fichiers et responsabilités](docs/visuels/tableau-22.svg)](docs/visuels/tableau-22.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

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

</details>

Le CSV est fourni séparément par la mission. Les exports et les fichiers de secrets restent locaux, exclus du dépôt.

<a id="installation"></a>
### 4.4 Installation et lancement

#### Prérequis

- Docker Desktop démarré avec les **conteneurs Linux** et Docker Compose disponible.
- Git pour cloner le dépôt (avec un compte autorisé s’il est privé), ou une archive du dépôt extraite localement.
- Le fichier `healthcare_dataset.csv` fourni pour la mission.
- Python local pour les scripts de vérification, de CRUD, d’export et de réimport. La migration conteneurisée utilise le Python de l’image.
- Les fichiers [docker-compose.yml](docker-compose.yml), [Dockerfile](Dockerfile) et le dossier [mongo-init](mongo-init) conservés dans leur organisation d’origine.

#### Récupérer le projet

Dans **PowerShell** :

```powershell
git clone https://github.com/wahid-nejjam/P05-migration-mongodb.git
cd projet5-migration-mongodb
docker info
docker compose version
```

Placer ensuite le CSV à la **racine du dépôt**, à côté de `migration.py`. Ne pas le déplacer dans un dossier `data/` : le Compose actuel attend `./healthcare_dataset.csv`.

#### Installer les dépendances des contrôles locaux

Dans le terminal Python utilisé pour les scripts :

```powershell
python -m pip install -r requirements.txt
```

Si JupyterLab est déjà utilisé, installer les dépendances dans son noyau avec `%pip install -r requirements.txt`. JupyterLab n’est pas une dépendance de l’image de migration ; les commandes `python ...` fonctionnent aussi depuis un terminal local correctement configuré.

#### Lancer la migration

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
### 4.5 Exécutions et contrôles

#### A1 · Vérifier le CSV sans écrire dans MongoDB

Depuis la racine, dans un **terminal Python local** :

```powershell
python -c "from migration import CHEMIN_CSV, verifier_csv; verifier_csv(CHEMIN_CSV)"
```

Ce contrôle exige les 15 colonnes attendues, refuse les champs vides et les conversions invalides, vérifie les montants finis et la chronologie des dates, et refuse un CSV sans données. Il conserve les doublons et les montants négatifs.

#### A3 · Comparer tout le contenu et les types BSON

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

#### A6 · Analyser le CSV et exécuter le CRUD

```powershell
python exercices_crud.py
```

Alternative JupyterLab : `%run exercices_crud.py`.

Ce script demande le mot de passe de `migration_app`, affiche les contrôles de qualité, puis crée, relit, modifie et supprime **`test_ligne_csv_2` dans `sejours_test`**. Il affiche un exemple de document source : réserver cet affichage aux données pédagogiques autorisées. L’exercice n’écrit pas dans la collection principale `sejours`.

#### A6 · Examiner l’index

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

#### A2/A5 · Rejouer le même fichier

Relancer `.\demarrer.ps1`, puis `python verification_migration.py`. Le total doit rester stable pour le **même CSV inchangé**. L’identifiant par numéro de ligne ne constitue pas une synchronisation générale d’un CSV réordonné ou raccourci.

#### A5 · Arrêter et observer le conteneur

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
    # Les valeurs des secrets proviennent uniquement de la saisie masquee.
    foreach ($variablePersistance in @("MONGODB_ADMIN_PASSWORD", "MONGODB_PASSWORD", "MONGODB_READ_PASSWORD")) {
        $secretPersistance = Read-Host "Secret a saisir pour $variablePersistance" -AsSecureString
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
### 4.6 Dictionnaire des 15 champs

Les **15 champs source** restent présents sous leurs noms d’origine, auxquels s’ajoute `_id` : un document de `sejours` contient donc 16 champs dans le modèle décrit.

[![4.6 Dictionnaire des 15 champs](docs/visuels/tableau-23.svg)](docs/visuels/tableau-23.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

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

</details>

**Champ technique :** `_id` est une chaîne `healthcare_ligne_N`. La première ligne de données, après l’en-tête, donne `healthcare_ligne_2`.

#### Choix de conservation

- **55 500 lignes conservées**, dont les **534 occurrences supplémentaires de doublons exacts**.
- **108 montants négatifs conservés**, faute de règle métier autorisant leur correction ou suppression. La devise n’est pas confirmée.
- Aucun nettoyage de casse ou d’espace ajouté aux textes stockés.
- Dates converties à partir d’une source sans heure ni fuseau ; la convention métier de fuseau reste à expliciter.
- Lots de **1 000** opérations `ReplaceOne` avec `upsert=True`.

La conversion et les types attendus n’équivalent pas à une validation clinique ou métier complète. Par exemple, la fonction actuelle ne vérifie pas une plage d’âge métier.

<a id="droits"></a>
### 4.7 Authentification et droits

[![4.7 Authentification et droits](docs/visuels/tableau-24.svg)](docs/visuels/tableau-24.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Compte | Base d’authentification | Rôle | Usage |
| --- | --- | --- | --- |
| `admin_projet5` | `admin` | `root` à l’initialisation | Administration du laboratoire. |
| `migration_app` | `migration_nosql` | `readWrite` | Migration, exercices et réimport. |
| `lecture_app` | `migration_nosql` | `read` | Comparaisons, lecture et export. |

</details>

Le rôle `readWrite` est large dans la base : il n’est pas limité à une seule collection ou à l’insertion.

#### Lecture autorisée et écriture refusée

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

#### Secrets et portée de la sécurité

[![Secrets et portée de la sécurité](docs/visuels/tableau-25.svg)](docs/visuels/tableau-25.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Variable requise par Compose | Compte associé |
| --- | --- |
| `MONGODB_ADMIN_PASSWORD` | `admin_projet5` |
| `MONGODB_PASSWORD` | `migration_app` |
| `MONGODB_READ_PASSWORD` | `lecture_app` |

</details>

Les secrets sont saisis à l’exécution. Aucun mot de passe ne doit être commité. Le lanceur retire ses variables de la session à la fin ; elles restent accessibles dans la configuration des conteneurs aux personnes disposant des droits Docker.

Le port publié est lié à `127.0.0.1`. **TLS n’est pas configuré** dans le laboratoire décrit : authentification et chiffrement des échanges sont deux sujets distincts.

<a id="export"></a>
### 4.8 Export et réimport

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

[![4.8 Export et réimport](docs/visuels/tableau-26.svg)](docs/visuels/tableau-26.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Étape | Saisie demandée | Sortie et effet |
| --- | --- | --- |
| Export | Mot de passe de `lecture_app` | Écrit `exports/sejours.jsonl` ; un fichier existant est remplacé. |
| Réimport | Mot de passe de `migration_app` | Crée une collection distincte ; conserver son nom exact affiché. |
| Comparaison | Nom de cette collection, puis mot de passe de `lecture_app` | Compare les documents par `_id` et contrôle les effectifs. |

</details>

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
### 4.9 Instance neuve et tests négatifs

#### Une instance de test distincte

[![Une instance de test distincte](docs/visuels/tableau-27.svg)](docs/visuels/tableau-27.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Paramètre | Valeur |
| --- | --- |
| Configuration | [compose.init-test.yml](compose.init-test.yml) |
| Projet Compose | `migration-nosql-init-test` |
| Accès Windows | `127.0.0.1:27020` |
| Volume déclaré | `mongodb_init_data`, distinct du volume principal |
| Initialisation | [mongo-init/01-users.js](mongo-init/01-users.js) |

</details>

Sur volume vide, l’image crée l’administrateur dans `admin`, puis le script crée les comptes applicatifs. **L’initialisation ne se rejoue pas sur un volume déjà initialisé.**

<details>
<summary><strong>Démarrer l’instance neuve dans PowerShell</strong></summary>

Docker Desktop doit être démarré. Depuis la racine du projet :

```powershell
try {
    # Les valeurs des secrets proviennent uniquement de la saisie masquee.
    foreach ($variableTest in @("MONGODB_ADMIN_PASSWORD", "MONGODB_PASSWORD", "MONGODB_READ_PASSWORD")) {
        $secretTest = Read-Host "Secret a saisir pour $variableTest" -AsSecureString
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

#### Résultats consignés et portée des essais

[![Résultats consignés et portée des essais](docs/visuels/tableau-28.svg)](docs/visuels/tableau-28.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Essai | Résultat documenté | Portée |
| --- | --- | --- |
| Création des comptes sur volume neuf, 20/11 | Connexions et rôles confirmés | Configuration isolée sur 27020. |
| Lecture et refus d’écriture | Lecture possible, `Unauthorized` pour le lecteur | Test sans ajout ni modification de document. |
| Migration sur instance neuve | 55 500 lignes et documents ; comparaison sans écart ; types conformes | Ne pas confondre avec un nouvel essai du lanceur principal sur volume vierge. |
| Source avec `Age` vide, 21/11 | `ValueError` : `Ligne 2 : champ vide : Age` | CSV temporaire ; source d’origine conservée. |
| Attente BSON `Age=string` volontairement erronée | `RuntimeError` de types incorrects | Copie du code en mémoire ; aucun document ni fichier Python modifié. |

</details>

Les deux essais négatifs ne sont pas fournis comme scripts de test autonomes dans le dépôt. Leur résultat documenté n’est pas une couverture exhaustive de tous les cas invalides.

<a id="bilan"></a>
## 5. Bilan, limites et perspectives

<a id="dashboard"></a>
<a id="resultats"></a>
### 5.1 Dashboard qualité et résultats


#### Tableau de bord interactif P05

[![Consulter le dashboard P05](https://img.shields.io/badge/Dashboard_P05-Consulter_les_indicateurs-087F8C?style=for-the-badge)](https://wahid-parcours-data-anime-2026.nejjamwahid.chatgpt.site/?projet=P05)

Le lien ouvre le tableau de bord filtré sur **P05** : résultats techniques documentés, avancement et jalons. Le menu **« P01 à P05 · tâches, ressources, Gantt et réseau »** donne accès aux tâches, aux affectations, au Gantt, au réseau technique et au mentorat.

| Jalon P05 | Date et état |
| --- | --- |
| Dépôt des livrables | **22 novembre 2026**, date communiquée par Wahid |
| Point mentor de préparation | **23 novembre 2026**, rencontre confirmée |
| Soutenance | **30 novembre 2026 à 11 h — heure de Paris**, à passer |
| Travaux / validation | Travaux terminés à **100 % selon déclaration** ; validation pédagogique en attente |

**Organisation du suivi :** rendez-vous avec Adrien Chambord chaque lundi depuis le **7 septembre 2026**, habituellement à **12 h**. Le prochain point est exceptionnellement prévu le **7 décembre 2026 à 10 h**, heure de Paris. La soutenance est planifiée au plus tôt la semaine suivant le point mentor de préparation après dépôt ; le projet suivant peut commencer dès le dépôt.

**Portée du dashboard :** les charges et dates détaillées sont des estimations reconstituées ; les valeurs techniques reprennent les essais consignés des 20 et 21 novembre, sans nouvelle exécution automatique. Le chemin critique affiché est technique et calculé **par projet**, sans l’attente de soutenance ; ce n’est pas le chemin critique global de la formation. Les modifications de charge dans l’atelier sont des simulations conservées dans le navigateur et ne modifient ni les scripts, ni les résultats de migration, ni les indicateurs globaux.

**Accès actuel : privé, avec connexion ChatGPT requise.** L’ouverture au jury ou aux professionnels et une adresse professionnelle sans mention de ChatGPT restent à préparer. Le dashboard statique ci-dessous et ses preuves restent consultables dans ce README, indépendamment de l’accès au site.


[![Dashboard qualité : fidélité, typage BSON, complétude, doublons et montants négatifs](docs/visuels/dashboard-migration.webp)](docs/visuels/dashboard-migration.webp)

**KPI qualité du fichier et du transfert :**

- **Fidélité : 100 %** — (55 500 − 0) / 55 500 × 100. La comparaison complète ne trouve aucun document absent ou différent.
- **Conformité BSON : 100 % sur les cinq champs contrôlés** — types attendus confirmés pour `Age`, `Room Number`, `Billing Amount`, `Date of Admission` et `Discharge Date`.
- **Complétude technique : 100 %**, déduite de la validation réussie du CSV — 15 champs obligatoires renseignés sur 55 500 lignes, soit 832 500 valeurs obligatoires. La présence d’une valeur ne prouve pas sa plausibilité métier.
- **Doublons exacts supplémentaires : 0,96 %** — 534 / 55 500 × 100, arrondi à deux décimales. Les occurrences sont conservées pour respecter la source.
- **Montants négatifs : 0,19 %** — 108 / 55 500 × 100, arrondi à deux décimales. Ils restent conservés et signalés.

**Interprétation :** les trois premiers taux décrivent la conformité technique contrôlée. Les doublons et montants négatifs sont des points de vigilance ; ils ne constituent pas automatiquement des erreurs et aucune correction métier arbitraire n’est appliquée. Les droits, le rejeu, la persistance du volume et le réimport sont des statuts de contrôle complémentaires. Ces résultats ne prouvent pas l’exactitude médicale des données.

**Portée :** synthèse statique des essais consignés les 20 et 21 novembre 2026. Après un rejeu des scripts, actualiser le dashboard et la slide 13 avec les résultats observés. La durée, le débit et la latence restent à mesurer. TLS, sauvegarde indépendante, restauration après incident et tests de charge restent à préparer.

[![5.1 Résultats et preuves](docs/visuels/tableau-29.svg)](docs/visuels/tableau-29.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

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

</details>

Les résultats ci-dessus reprennent les exécutions déjà consignées dans le projet. Les programmes produisent leurs sorties à la demande ; aucun tableau de bord ou badge de CI ne recalcule automatiquement ces valeurs dans ce README.

<a id="tracabilite"></a>
#### Traçabilité des fonctions

[![Traçabilité des fonctions](docs/visuels/tableau-30.svg)](docs/visuels/tableau-30.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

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

</details>

<a id="limites"></a>
### 5.2 Limites et évolutions

[![5.2 Limites et évolutions](docs/visuels/tableau-31.svg)](docs/visuels/tableau-31.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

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

</details>

<a id="etude-aws"></a>
#### Perspective AWS

La mission demande des **recherches**, sans déploiement cloud à réaliser dans cette étape. Cette étude est à discuter avec le mentor et n’est pas évaluée comme un déploiement dans le cadre décrit.

[![Perspective AWS](docs/visuels/tableau-32.svg)](docs/visuels/tableau-32.svg)

<details>
<summary>Version texte du tableau et liens actifs</summary>

| Option | Rôle à étudier | Point de décision |
| --- | --- | --- |
| Amazon S3 | Stocker des fichiers sources et exports. | Accès, conservation et coûts. |
| Amazon DocumentDB | Service documentaire avec compatibilité MongoDB. | Tester les opérations et comportements utilisés. |
| Amazon ECS | Exécuter les conteneurs. | Concevoir le stockage, la disponibilité et la reprise. |
| Amazon RDS | Service de bases relationnelles. | La formulation « RDS pour MongoDB » du scénario ne correspond pas à un moteur MongoDB proposé par RDS. |

</details>

Les coûts dépendent notamment de la région, du calcul, du stockage, des I/O, des sauvegardes et des transferts. Aucun prix ni déploiement AWS n’est présenté comme validé.

Sources officielles pour poursuivre l’étude : [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html), [différences DocumentDB / MongoDB](https://docs.aws.amazon.com/documentdb/latest/devguide/functional-differences.html), [stockage des tâches ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_data_volumes.html).

<a id="remise"></a>
### 5.3 Préparation de la remise

#### Versionnement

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

Adapter la branche si le travail est réalisé sur une branche dédiée. Ne pas ajouter le CSV, les exports ou des secrets. Si le dépôt est privé, l’évaluateur doit disposer d’un accès autorisé.

#### Livrables et soutenance

- [ ] Lien GitHub des scripts accessible à l’évaluateur.
- [ ] README à jour et cohérent avec les scripts de la révision retenue.
- [ ] Copie du fichier Compose pour la remise, avec ses fichiers associés disponibles dans le dépôt.
- [ ] Présentation de 18 diapositives : contexte, livrables, bête à cornes, pieuvre, fonctions FP/FC, SADT, choix, modèle, architecture, workflow, accès, démonstration, résultats, AWS, bilan, planning/coûts, graphiques et questions.
- [ ] Dossier ZIP et fichiers nommés selon les consignes OpenClassrooms.
- [ ] Fiche officielle d’autoévaluation complétée et discutée avec le mentor.
- [ ] Démonstration locale répétée ; présentation de 15 minutes visée, puis discussion et débrief.
- [ ] Résultats réels de la nouvelle exécution relevés ; portée de chaque preuve expliquée.

Le README décrit le fonctionnement et les résultats du laboratoire. La préparation de la remise et les conditions de production restent des étapes distinctes.

#### Navigation pendant la soutenance

Le PowerPoint conserve les schémas d’architecture et de workflow nécessaires à l’oral. Le détail des analyses, le planning, le coût et les preuves restent dans ce README. Les 18 diapositives visent 15 minutes, dont 5 minutes de démonstration. Pendant les 10 minutes de discussion, ouvrir directement les rubriques du sommaire ou les scripts concernés. Les 5 dernières minutes sont réservées au débrief.

Les notes Speaker contiennent le discours et les commandes de démonstration. Le mode Présentateur et les animations doivent être essayés dans PowerPoint sur le poste de soutenance.


<div align="center">

**NEJJAM Wahid** · Projet 5 · Migration et exploitation de données avec MongoDB

[Revenir au sommaire](#sommaire)

</div>


