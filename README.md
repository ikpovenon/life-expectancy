# WHO Life Expectancy — Analyse et estimation de l'espérance de vie (2000–2015)

## Présentation du projet

Pourquoi l'espérance de vie varie-t-elle entre les pays et dans quelle mesure les indicateurs sanitaires, économiques et éducatifs permettent-ils de l'estimer ? Ce projet collectif de science des données explore ces questions, depuis le diagnostic des données jusqu'au déploiement d'une application interactive.

**Périmètre :** 2 938 observations pays–année, 193 pays initialement représentés, 23 colonnes après fiabilisation et un panel équilibré de 183 pays pour les analyses longitudinales.

**[Tester l'application Streamlit](https://life-expectancy-estimation.streamlit.app/)**

## Objectifs analytiques

- Comparer les pays, les statuts de développement et les évolutions temporelles.
- Identifier les associations entre l'espérance de vie et les indicateurs sanitaires, économiques et éducatifs.
- Identifier des profils de pays par analyse multivariée.
- Construire, comparer et interpréter des modèles d'estimation de l'espérance de vie.
- Communiquer les résultats dans une présentation Quarto et mettre à disposition une application interactive.

## Méthodologie

Le projet suit une démarche inspirée de **CRISP-DM**, avec une gestion Agile/Scrum dans Jira organisée autour de questions analytiques, de User Stories (LEP) et de livrables. Les notebooks documentent les traitements, résultats et interprétations ; Git et GitHub assurent le versionnage et la collaboration.

### Préparation et fiabilisation

Diagnostic des valeurs manquantes, doublons, incohérences et valeurs atypiques ; rapprochement des sources externes par code ISO3 et année ; reconstruction d'indicateurs ; remplacement intégral de `life_expectancy` par la série de la Banque mondiale ; documentation et export des données fiabilisées.

Le jeu final de cette étape comporte 2 938 lignes, 23 colonnes, aucun doublon ISO3–année et deux valeurs manquantes de l'espérance de vie. Les données nécessitent encore des traitements adaptés aux analyses et à la modélisation.

## Travaux réalisés et principaux résultats

| Référence | Analyse | Résultat principal |
|---|---|---|
| LEP-2 | Diagnostic initial | Identification des problèmes de qualité et préparation des traitements. |
| Fiabilisation | Intégration de sources officielles | Harmonisation des indicateurs et conservation des 2 938 observations. |
| LEP-14 | Classement des pays | Stabilité des rangs entre 2000 et 2015 (Spearman : 0,963). |
| LEP-15 | Statut de développement | Écart moyen entre catégories Developed et Developing : 12,30 ans en 2000 et 10,79 ans en 2015. |
| LEP-16 | Évolution temporelle | Moyenne non pondérée des 183 pays : 66,40 à 71,20 ans entre 2000 et 2015. |
| LEP-17 | Facteurs sanitaires | Associations négatives particulièrement fortes avec la mortalité des enfants. |
| LEP-18 | Facteurs socioéconomiques et éducatifs | Associations positives avec le revenu et la scolarisation. |
| LEP-19 | Synthèse des associations | Médianes des corrélations annuelles de Spearman : mortalité avant cinq ans −0,946 ; mortalité infantile −0,941 ; RNB par habitant +0,858. |
| LEP-20 | Préparation de la modélisation | 18 entrées et séparation chronologique des ensembles. |
| LEP-100 | ACP et K-means | Quatre axes expliquent 86,27 % de la variance ; deux groupes de 125 et 58 pays, dont les espérances de vie médianes sont de 73,76 et 57,96 ans. |
| LEP-21 | Modèle de référence | Régression linéaire multiple : MAE de validation de 1,95 an. |
| LEP-22 | Comparaison des modèles | Forêt aléatoire retenue : MAE de validation de 1,05 an. |
| LEP-23 | Interprétation du modèle | Importance par permutation et analyse des erreurs, notamment selon le statut de développement. |
| Démonstration 2016 | Application du pipeline | Deux exemples hors période d'entraînement : Canada et Afrique du Sud. |

### Modélisation et évaluation

| Ensemble | Période | Rôle |
|---|---|---|
| Entraînement | 2000–2011 | Ajustement initial des modèles |
| Validation | 2012–2013 | Comparaison et sélection |
| Test final | 2014–2015 | Évaluation du modèle retenu |

La forêt aléatoire est réentraînée sur 2000–2013 après sélection. Les valeurs manquantes des entrées sont imputées à partir des médianes calculées sur les données de référence, par statut de développement, avec une médiane globale de secours.

| Indicateur sur le test final (366 observations) | Résultat |
|---|---:|
| MAE — erreur absolue moyenne | 0,88 an |
| RMSE — racine de l'erreur quadratique moyenne | 1,31 an |
| R² — coefficient de détermination | 0,9754 |

## Technologies

- **Analyse :** Python, Pandas, NumPy, SciPy, Matplotlib, Seaborn, missingno, pyampute, GeoPandas.
- **Modélisation :** scikit-learn et joblib.
- **Collecte :** requests et openpyxl.
- **Documentation et automatisation :** Jupyter, nbformat et Quarto.
- **Collaboration et déploiement :** Git, GitHub, Jira et Streamlit.

## Structure du dépôt

Arborescence simplifiée (principaux fichiers) :

```text
life-expectancy/
├── data/
│   ├── raw/
│   ├── external/
│   └── processed/
├── notebooks/
│   ├── 01_diagnostic_initial_qualite_des_donnees.ipynb
│   ├── 02_preparation_fiabilisation_des_donnees.ipynb
│   ├── 03_LEP_14_classement_pays.ipynb
│   ├── 04_LEP_15_statut_developpement.ipynb
│   ├── 05_LEP_16_evolution_temporelle.ipynb
│   ├── 06_LEP_17_facteurs_sanitaires.ipynb
│   ├── 07_LEP_18_facteurs_socioeconomiques_educatifs.ipynb
│   ├── 08_LEP_19_associations_les_plus_fortes.ipynb
│   ├── 09_LEP_20_preparation_clustering_acp_modelisation.ipynb
│   ├── 10_LEP_100_acp_clustering_profils_pays.ipynb
│   ├── 11_LEP_21_modele_reference.ipynb
│   ├── 12_LEP_22_comparaison_modeles.ipynb
│   ├── 13_LEP_23_interpretation_modele.ipynb
│   └── demo_2016.ipynb
├── models/
│   └── lep22_foret_aleatoire.joblib
├── reports/
│   ├── tables/
│   ├── presentation.qmd
│   ├── presentation_tags.csv
│   └── styles.css
├── scripts/
│   ├── build_presentation.py
│   ├── inventory_notebooks.py
│   └── tag_notebooks.py
├── app.py
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Installation

Prérequis : Git, Python 3.11 et, pour le rapport, [Quarto CLI](https://quarto.org/).

Exemple sous Windows PowerShell, depuis un terminal :

```powershell
git clone https://github.com/ikpovenon/life-expectancy.git
cd life-expectancy
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pip check
```

`requirements.txt` contient les dépendances de production de Streamlit ; `requirements-dev.txt` inclut ces dépendances et celles nécessaires aux analyses. Les versions proviennent de l'environnement de développement utilisé ; une installation vierge reste à valider.

## Reproduire les analyses

Lancer Jupyter depuis la racine du dépôt :

```powershell
.\.venv\Scripts\python.exe -m jupyter notebook
```

Utiliser le noyau Python de l'environnement créé. Exécuter les notebooks dans l'ordre numérique, puis `demo_2016.ipynb`. Respecter les chemins relatifs et les prérequis de chaque notebook, notamment la présence des données externes et du module local `pretraitement_lep`. Les archives externes ZIP sont exclues du versionnage : les récupérer si nécessaire selon les indications des notebooks. Les versions des données externes peuvent évoluer.

## Générer la présentation Quarto

La présentation HTML rassemble les résultats enregistrés des notebooks et les interprétations extraites de cellules identifiées par des tags. Le script de construction vérifie les références et extrait les cellules Markdown avant de lancer Quarto.

Depuis la racine du dépôt :

```powershell
$env:QUARTO_PYTHON = (Resolve-Path .\.venv\Scripts\python.exe).Path
quarto check jupyter
.\.venv\Scripts\python.exe scripts/build_presentation.py --extract-only
.\.venv\Scripts\python.exe scripts/build_presentation.py
Invoke-Item reports/presentation.html
```

Les sorties enregistrées doivent être présentes dans les notebooks. La construction du rapport ne réentraîne pas les modèles ; les synthèses éditoriales et chiffres saisis dans le QMD doivent être revérifiés si les analyses changent. Le HTML et les cellules Markdown générées ne sont pas versionnés.

## Application Streamlit

Application en ligne : [Life Expectancy Estimation](https://life-expectancy-estimation.streamlit.app/).

Pour la lancer localement après installation des dépendances :

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Limites et perspectives

Les corrélations ne démontrent pas la causalité. Le modèle estime l'espérance de vie à partir d'indicateurs contemporains : il ne constitue pas une prévision autonome du futur. La proximité conceptuelle entre les indicateurs de mortalité et l'espérance de vie, les valeurs imputées et la couverture historique doivent être prises en compte. Les deux exemples de 2016 ne constituent pas une validation générale. Une évaluation sur davantage de données récentes et une analyse approfondie des erreurs constituent des perspectives utiles.

## État d'avancement

Diagnostic, fiabilisation, analyses exploratoires et multivariées, modélisation, démonstration Streamlit et présentation Quarto réalisés. La revue finale des résultats et la validation de la reproductibilité restent à consolider.

## Équipe — Groupe 8

- Ista Kpovenon
- Sylvain Effohi
- Émile Nibasumba
- Rosnys

## Sources principales

- [Life Expectancy (WHO) — Kaggle](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who)
- [Banque mondiale — World Development Indicators](https://databank.worldbank.org/source/world-development-indicators)
- [OMS / UNICEF — Estimations de couverture vaccinale](https://immunizationdata.who.int/)
- [UNICEF — Immunization](https://data.unicef.org/topic/child-health/immunization/)
- [OMS — Indicateurs de corpulence](https://www.who.int/data/gho/data/themes/topics/indicator-groups/GHO/bmi-among-adults)
- PNUD — séries historiques des indices de développement humain (`HDR25_Composite_indices_complete_time_series_pnud.csv`).
- Nations Unies — série de mortalité adulte 45q15 (démonstration 2016).

Les notebooks précisent les fichiers et les transformations effectivement utilisés.
