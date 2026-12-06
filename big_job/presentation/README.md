# Présentation du Big Job — ~15 minutes

Fichier : **`Presentation_Big_Job.pptx`** (12 slides, format 16:9).

Les **notes orateur détaillées** sont intégrées à chaque slide (onglet
« Notes » de PowerPoint) et également disponibles dans
**`notes_presentation.md`** pour une lecture à l'écran ou à l'impression.

## Plan et minutage

| # | Slide | Temps |
|---|---|---:|
| 1 | Titre — accroche et chiffre clé | 0:30 |
| 2 | Sommaire — cinq mouvements | 0:45 |
| 3 | Jobs 1–9 — le socle SQL sur une slide | 1:30 |
| 4 | Big Job — contexte et problématique | 1:15 |
| 5 | Stack technique et architecture | 1:15 |
| 6 | Construction — six étapes | 1:15 |
| 7 | Modèle de données et facteurs GIEC | 1:00 |
| 8 | Analyse exploratoire — constats et régions | 1:30 |
| 9 | Point clé — mix vs émissions (charbon) | 1:15 |
| 10 | L'application — parcours et aperçu | 1:15 |
| 11 | Résultats — Albanie, 210,24 kg, 9 arbres | 1:30 |
| 12 | Bilan et perspectives | 0:45 |

Environ 14 minutes de contenu, plus les questions.

## Notes orateur

Chaque note suit le même format :

- **TEMPS** : durée indicative ;
- **CE QUE JE DIS** : le script à dire, en français parlé ;
- **DÉTAILS TECHNIQUES** : les précisions à sortir si le coach pose une
  question (fichiers, fonctions, formules, choix de conception) ;
- **TRANSITION** : la phrase de passage vers la slide suivante.

La slide 12 contient en plus une liste de **questions probables et de
réponses** (SQLite vs MySQL, ETL, médianes, origine du 477,5, arbres,
tests, limites, RGPD). Le fichier `notes_presentation.md` se termine par
un **mémo chiffres clés** et les commandes utiles.

## Régénérer les slides

```bash
cd big_job/presentation
python make_slides.py
```

Le script `make_slides.py` reprend les couleurs de `static/style.css`
(encre `#15231D`, papier `#ECEFE7`, forêt `#1E3A30`, ambre `#D99A3A`) et
réutilise les captures de l'application présentes dans `assets/`. Les notes
sont définies dans `notes_content.py`.

## Contenu des slides

- **Slides 1–3** : présentation, plan, résumé des jobs 1 à 9.
- **Slides 4–7** : contexte du Big Job, stack, démarche, modèle de données.
- **Slides 8–9** : analyse exploratoire et lecture « mix vs émissions ».
- **Slides 10–11** : aperçu de l'application et résultat vérifiable.
- **Slide 12** : bilan et perspectives.
