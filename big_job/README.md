# Big Job — Calculateur d'empreinte carbone

Application Flask qui traduit le mix électrique d'un pays ou d'une région du
monde en émissions de CO₂ (gCO₂/kWh), puis en émissions annuelles et en nombre
d'arbres à planter.

## Lancer l'application

```bash
cd big_job
python -m pip install -r requirements.txt
python etl.py        # (re)construit carbonfootprint.db depuis ../data/
python app.py        # http://127.0.0.1:5000
```

Le CSV source est `../data/carbon-footprint-data.csv`. L'ETL est idempotent :
`python etl.py` recrée les tables `Country` et `World` à chaque exécution.
L'application reconstruit aussi la base automatiquement si elle manque ou si le
CSV a été modifié depuis.

## Structure

```
big_job/
├── app.py              Application Flask (routes, calculs, requêtes d'analyse)
├── etl.py              ETL CSV → SQLite (carbonfootprint.db)
├── schema.sql          Création de la base et des tables (version MySQL)
├── analysis.sql        Requêtes d'analyse exploratoire (question 3)
├── requirements.txt    Dépendances Python
├── templates/
│   ├── base.html       Gabarit commun
│   ├── index.html      Contexte, aperçu des données, observations, sélecteur
│   ├── result.html     Tableau par source, total, émissions annuelles, arbres
│   ├── _selector.html  Sélection box pays / région (macro Jinja)
│   └── _ribbon.html    Ruban d'intensité (macro Jinja)
└── static/style.css    Feuille de style
```

## Données

Le fichier CSV contient, séparés par une ligne vide :

- les **141 pays** (table `Country`) ;
- les **8 agrégats régionaux**, dont la moyenne mondiale `World` (table
  `World`).

Chaque ligne donne le pourcentage d'utilisation en 2015 de six sources :
charbon, gaz, pétrole, hydraulique, renouvelable (solaire) et nucléaire.

## Formules

Facteurs d'émission médians du GIEC (2014), en gCO₂/kWh :

| Source | Médiane |
|---|---:|
| Charbon | 820 |
| Gaz naturel | 490 |
| Pétrole | 740 |
| Hydraulique | 24 |
| Renouvelable (solaire) | 41 |
| Nucléaire | 12 |

- **Contribution d'une source** = *(pourcentage d'utilisation / 100) × médiane*.
- **Émissions totales** = somme des contributions des six sources (gCO₂/kWh).
- **Émissions annuelles** = *(émissions totales / 1000) × 8 760 h × puissance kW*
  en kg CO₂/an.
- **Arbres nécessaires** = *arrondi supérieur(émissions annuelles / 25 kg)*.

Exemple du sujet, Albanie (100 % hydraulique) pour 1 kW :

```
24 gCO₂/kWh → 0,024 kgCO₂/kWh
0,024 × 24 h × 365 × 1 = 210,24 kg CO₂/an
210,24 / 25 = 8,41 → 9 arbres
```

## Correspondance avec le sujet

| Question | Réalisation |
|---|---|
| 1 | Dataset récupéré dans `data/` |
| 2 | Tables `Country` / `World` : `schema.sql` (MySQL) et `etl.py` (SQLite) |
| 3 | Analyse exploratoire : `analysis.sql` + cartes « Observations » de l'accueil |
| 4 | Flask : contexte, aperçu du jeu de données, observations |
| 5 | Parts de chaque source dans les émissions : requête 10 de `analysis.sql` |
| 6 | Selection box pays / région |
| 7 | Tableau source → % d'utilisation, médiane, contribution, part des émissions |
| 8 | Carte « Intensité carbone » (somme des contributions) |
| 9 | Formulaire de puissance et émissions annuelles |
| 10 | Nombre d'arbres (25 kg CO₂ absorbés par arbre et par an) |

## Notes techniques

- **SQLite par défaut** pour que l'application démarre sans serveur à
  configurer. `schema.sql` fournit l'équivalent MySQL (`CREATE DATABASE
  CarbonFootprint`) si besoin.
- Les requêtes SQL sont paramétrées (pas de concaténation de l'entrée
  utilisateur) et les identifiants pays/région sont validés contre la base.
- Le rendu est responsive, accessible au clavier et respecte
  `prefers-reduced-motion`.
