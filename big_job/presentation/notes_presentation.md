# Notes orateur — Carbone/kWh

Présentation de 12 slides, environ 15 minutes. Notes détaillées par slide, puis mémo chiffres et commandes.

## Slide 1

TEMPS : 30 s.

CE QUE JE DIS :
« Bonjour. Je vais vous présenter le fil rouge de ce projet : neuf jobs SQL, puis un Big Job qui met ces compétences au service d'un calculateur d'empreinte carbone de l'électricité.

Le chiffre à droite est mon point de départ : 477,5 grammes de CO₂ par kilowattheure pour le mix électrique mondial en 2015. Ce n'est pas une moyenne officielle : c'est la somme des contributions des six sources, calculée avec les médianes du GIEC 2014. »

DÉTAILS TECHNIQUES :
- Big Job = application Flask + base Country/World + requêtes d'analyse + restitution HTML.
- 141 pays, 8 régions, six sources : charbon, gaz, pétrole, hydraulique, renouvelable (solaire), nucléaire.
- Le ruban en bas encode la part de chaque source dans les émissions mondiales, pas la part du mix.

TRANSITION :
« Je commence par un plan rapide, puis je résume les neuf jobs avant d'entrer dans le Big Job. »

---

## Slide 2

TEMPS : 45 s.

CE QUE JE DIS :
« Cinq mouvements. D'abord les jobs 1 à 9, qui couvrent le socle SQL : sélection, filtres, motifs, tri, sous-requêtes, agrégats, jointures, DDL/DML et analyse exploratoire.

Ensuite le contexte du Big Job, la stack et la construction, puis l'analyse exploratoire et enfin l'application et les résultats. »

CE QUE JE PRÉCISE SI BESOIN :
- Les scripts SQL sont dans Jobs/job1.sql à Jobs/job9.sql ; tout le Big Job est dans big_job/.
- Le fil rouge : chaque notion des jobs réapparaît dans le Big Job — filtres, agrégats, jointures, analyse, puis application.

TRANSITION :
« Je commence par le résumé des neuf jobs. »

---

## Slide 3

TEMPS : 1 min 30.

CE QUE JE DIS :
« Les neuf jobs suivent une progression volontaire.

1. Job 1 : sélection et filtres sur la table world — SELECT, WHERE, opérateurs de comparaison.
2. Job 2 : les motifs de texte avec LIKE et les jokers % et _.
3. Job 3 : tri et conditions sur la table students — WHERE age > 20, ORDER BY ASC/DESC.
4. Job 4 : filtres multi-critères sur nobel — année, sujet, lauréat, BETWEEN.
5. Job 5 : sous-requêtes — comparer la population d'un pays à celle de la Russie, ou son PIB à celui de l'Italie.
6. Job 6 : agrégats — SUM, GROUP BY, HAVING sur la population, les régions et les surfaces.
7. Job 7 : jointures sur la base UEFA EURO 2012 — game, goal, eteam ; jointures id=matchid, teamid=id, team1=eteam.id ; buts allemands, buts de Mario, buts dans les 10 premières minutes, stades, comptages par équipe et par stade.
8. Job 8 : DDL/DML sur SomeCompany — CREATE DATABASE/TABLE, clés étrangères, INSERT, UPDATE, DELETE, jointures Employees/Departments, département Marketing, table Projects et requête de productivité.
9. Job 9 : analyse exploratoire de world — 14 requêtes sur l'alphabétisation, la mortalité infantile, la natalité/mortalité, la migration nette, les terres arables, le climat, les côtes, la téléphonie et la structure économique.

La progression va de la requête simple à la construction de schéma, puis à l'analyse de données. »

DÉTAILS TECHNIQUES (si on m'interroge) :
- Job 7 — cardinalités : une équipe joue 0..n matchs ; un match fait intervenir exactement deux équipes via team1 et team2 ; un but appartient à exactement un match et est marqué pour exactement une équipe ; une équipe peut marquer 0..n buts.
- Job 8 — clés étrangères croisées : Employees.department_id → Departments.department_id et Departments.department_head → Employees.employee_id. J'ai créé les deux tables puis ajouté les contraintes avec ALTER TABLE, car elles se référencent mutuellement. J'ai inséré 9 employés (la consigne en demandait 6 à 9), les départements IT, Project Management et Human Resources, puis le département Marketing et la table Projects.
- Job 9 — préparation : le CSV world utilise la virgule décimale et des noms de colonnes avec espaces ; j'ai supposé une table world nettoyée (literacy, net_migration, infant_mortality, arable, climate, coastline, phones, agriculture, industry, service).

TRANSITION :
« C'est exactement cette boîte à outils que j'utilise dans le Big Job, à commencer par le contexte. »

---

## Slide 4

TEMPS : 1 min 15.

CE QUE JE DIS :
« Le Big Job part d'une question simple : combien de CO₂ pour un kilowattheure, selon le pays ?

L'empreinte carbone mesure les émissions de gaz à effet de serre imputables à une activité humaine. Ici, je me limite à la production d'électricité en 2015.

Le dataset donne, pour 141 pays et 8 régions, le pourcentage d'utilisation de six sources : charbon, gaz, pétrole, hydraulique, renouvelable solaire et nucléaire.

Pour traduire ces pourcentages en émissions, j'utilise les médianes du GIEC 2014 : 820 gCO₂/kWh pour le charbon, 490 pour le gaz, 740 pour le pétrole, 24 pour l'hydraulique, 41 pour le solaire et 12 pour le nucléaire.

La contribution d'une source est donc : pourcentage d'utilisation divisé par 100, multiplié par la médiane. L'intensité du pays est la somme des six contributions. »

DÉTAILS TECHNIQUES :
- Ce n'est pas un inventaire national d'émissions : c'est une intensité par kWh. Le total annuel dépendra de la puissance consommée.
- Les médianes sont les valeurs centrales des fourchettes du GIEC ; on pourrait prendre le minimum ou le maximum pour tester la sensibilité.
- Le dataset contient deux tables : Country (141 lignes) et World (8 agrégats, dont la moyenne mondiale).
- La ligne World du dataset vaut 40,7 % charbon, 21,6 % gaz, 4,1 % pétrole, 16,2 % hydraulique, 6,0 % renouvelable, 10,6 % nucléaire.

TRANSITION :
« Voyons comment j'ai construit ça techniquement. »

---

## Slide 5

TEMPS : 1 min 15.

CE QUE JE DIS :
« La chaîne est volontairement simple.

Le CSV source est lu par un script Python, etl.py, qui le nettoie et le charge dans une base SQLite, carbonfootprint.db. L'application Flask, app.py, interroge cette base, fait les calculs de contribution et expose deux routes : la page d'accueil et la page résultat. Les templates Jinja produisent le HTML, et une feuille CSS unique gère la mise en forme. »

DÉTAILS TECHNIQUES :
- Python 3 et bibliothèque standard : csv, sqlite3, pathlib, math. Pas de pandas dans l'application.
- Flask 3 + Jinja2. Routes : / (accueil) et /resultat (résultat).
- SQLite par défaut : zéro configuration, un seul fichier, suffisant pour 149 lignes. Le fichier schema.sql contient l'équivalent MySQL (CREATE DATABASE CarbonFootprint, tables Country et World) pour un passage en production.
- HTML/CSS sans framework : responsive, focus clavier visible, prefers-reduced-motion.
- Diagramme : CSV → etl.py (nettoyage, import idempotent) → carbonfootprint.db → app.py (requêtes, calculs, validation) → templates/static → navigateur.
- ensure_database() reconstruit la base si elle manque ou si le CSV est plus récent que la base.
- Un seul point d'entrée : python app.py. La base peut être reconstruite avec python etl.py.

TRANSITION :
« Comment je suis passé du CSV à l'interface, concrètement ? »

---

## Slide 6

TEMPS : 1 min 15.

CE QUE JE DIS :
« Six étapes.

1. Importer : le CSV est encodé en cp1252, séparé par des points-virgules, avec des virgules décimales. Je remplace les virgules par des points, je nettoie les noms, et j'utilise la ligne vide du fichier pour séparer les 141 pays des 8 agrégats régionaux.
2. Modéliser : deux tables, Country et World, avec une clé primaire, un nom unique et six colonnes numériques.
3. Analyser : dix requêtes SQL dans analysis.sql — mix mondial, intensité par pays, top/flop, intensité par région, part du charbon, pays bas carbone, pays charbonniers, contributions par source, parts par pays.
4. Calculer : contributions, total, émissions annuelles et arbres, en Python et en SQL.
5. Exposer : deux routes Flask, un paramètre entity de la forme country|Albania ou world|World, une validation stricte : 400 si le format est mauvais, 404 si l'entité n'existe pas. Toutes les requêtes SQL sont paramétrées.
6. Soigner : le ruban, la sélection, les tableaux, le responsive, l'accessibilité. »

DÉTAILS TECHNIQUES :
- ETL : build_database() supprime et recrée les tables à chaque exécution ; ensure_database() compare la date du CSV et celle de la base.
- Nettoyage : clean_name() remplace le tiret conditionnel de « Sub-Saharan Africa » ; to_float() gère « 12,5 » et « 12.5 ».
- Validation : entity.partition("|"), kind ∈ {country, world}, nom recherché en base avec une requête paramétrée.
- Vérifications : 141 pays / 8 régions ; routes 200 ; cas 400 et 404 ; puissance invalide → 1 kW et message d'erreur ; captures desktop et mobile.

TRANSITION :
« Regardons le modèle de données et les facteurs d'émission. »

---

## Slide 7

TEMPS : 1 min.

CE QUE JE DIS :
« Les deux tables ont la même structure : un identifiant, un nom unique et six pourcentages. Country stocke les pays ; World stocke les agrégats régionaux, avec une ligne « World » qui est la moyenne mondiale.

Il n'y a pas de clé étrangère entre les deux : ce sont deux niveaux d'agrégation indépendants.

Le tableau de droite donne les facteurs d'émission médians et deux lectures : la part du mix et la part des émissions. Par exemple, le charbon représente 40,7 % du mix mondial mais 69,9 % de l'intensité carbone. C'est cette différence que je vais expliquer sur la slide suivante. »

DÉTAILS TECHNIQUES :
- DDL SQLite : Country(country_id INTEGER PRIMARY KEY AUTOINCREMENT, country_name TEXT UNIQUE, coal/gas/oil/hydro/renewable/nuclear REAL). World : même chose avec region_name.
- schema.sql : version MySQL avec DECIMAL(5,1), utf8mb4.
- La somme des six contributions donne l'intensité en gCO₂/kWh.
- Les pourcentages viennent du dataset et ne totalisent pas toujours exactement 100 % ; je les utilise tels quels.
- Les facteurs : charbon 820, gaz 490, pétrole 740, hydraulique 24, renouvelable 41, nucléaire 12 gCO₂/kWh.

TRANSITION :
« Voici ce que les requêtes d'analyse font ressortir. »

---

## Slide 8

TEMPS : 1 min 30.

CE QUE JE DIS :
« Quatre constats.

Le monde est à 477,5 gCO₂/kWh. Le charbon pèse 69,9 % des émissions. L'écart entre le pays le plus intense et le moins intense est de 34,8 : Botswana 816,6 contre Switzerland 23,5. Et 16 pays produisent au moins 90 % de leur électricité sans combustion fossile.

Le graphique classe les régions : South Asia est la plus intense à 626,8, East Asia & Pacific à 585,1, Middle East & North Afrika à 555,9, Sub-Saharan Africa à 501,6, North America à 428,8, Europe & Central à 337,3 et Latin America & Caribbean à 273,2.

Enfin, 19 pays dépendent du charbon pour plus de la moitié de leur électricité. »

DÉTAILS TECHNIQUES :
- Requête type : SELECT region_name, ROUND((coal*820 + gas*490 + oil*740 + hydro*24 + renewable*41 + nuclear*12)/100.0, 1) AS intensity FROM World WHERE region_name <> 'World' ORDER BY intensity DESC.
- Les mêmes expressions sont utilisées pour les pays (Country) et pour les agrégats (World).
- La part du charbon est calculée comme contribution du charbon / intensité totale × 100.
- Le graphique est construit à partir de cette requête ; les barres ont toutes la même couleur pour laisser l'attention sur les valeurs et sur le ruban.
- Limite : données 2015 et médianes GIEC ; ce sont des ordres de grandeur, pas des mesures.

TRANSITION :
« Le point le plus important est le décalage entre part du mix et part des émissions. »

---

## Slide 9

TEMPS : 1 min 15.

CE QUE JE DIS :
« Les deux barres ont la même largeur, donc la même échelle de 100 %. En haut, la part d'utilisation de chaque source dans le mix mondial. En bas, sa part dans l'intensité carbone.

Le charbon passe de 40,7 à 69,9 % : il est 1,7 fois surreprésenté dans les émissions. Le gaz passe de 21,6 à 22,2 %, le pétrole de 4,1 à 6,4 %. À l'inverse, l'hydraulique passe de 16,2 à 0,8 %, le renouvelable de 6,0 à 0,5 % et le nucléaire de 10,6 à 0,3 %.

Le bas carbone, c'est-à-dire hydro + renouvelable + nucléaire, représente 32,8 % du mix mais moins de 2 % des émissions.

Conclusion : réduire le charbon a beaucoup plus d'effet que réduire une source déjà bas carbone. »

DÉTAILS TECHNIQUES :
- Facteur de concentration = 69,9 / 40,7 = 1,72.
- Attention : ce sont des parts d'intensité, pas des émissions totales ; pour un pays, il faudrait multiplier par la consommation réelle.
- Les petites sources sont visuellement écrasées dans la barre du bas ; c'est justement le message.
- Le ruban et la légende utilisent les mêmes couleurs dans toute l'application.

TRANSITION :
« Voyons comment l'application restitue tout ça à l'utilisateur. »

---

## Slide 10

TEMPS : 1 min 15.

CE QUE JE DIS :
« L'application propose un parcours en trois gestes : choisir un pays ou une région, lire le détail par source, puis ajuster la puissance pour obtenir les émissions annuelles et le nombre d'arbres.

L'accueil présente le contexte, un aperçu des données, les observations calculées en SQL et le sélecteur. Le sélecteur contient les 141 pays et les 8 régions, avec « Monde (moyenne globale) » pour la ligne World.

Le formulaire envoie un paramètre entity, par exemple country|Albania. La route résultat valide ce paramètre avant d'interroger la base. »

DÉTAILS TECHNIQUES :
- Templates : index.html pour l'accueil, result.html pour le résultat, base.html pour le gabarit.
- Le sélecteur est un <select> avec deux <optgroup> : Pays et Régions du monde.
- La route /resultat lit entity et puissance ; format invalide → 400 ; entité inconnue → 404.
- Les observations de l'accueil ne sont pas écrites en dur : elles viennent de build_observations() et de requêtes SQL.
- Le rendu est responsive ; les tableaux défilent horizontalement sur mobile ; les focus clavier sont visibles ; les animations respectent prefers-reduced-motion.
- Le ruban d'intensité est l'élément visuel récurrent : il montre la part de chaque source dans les émissions.

TRANSITION :
« Prenons l'exemple de l'Albanie, celui du sujet. »

---

## Slide 11

TEMPS : 1 min 30.

CE QUE JE DIS :
« L'Albanie est un cas simple : 100 % hydraulique.

Dans le tableau, le charbon, le gaz, le pétrole, le renouvelable et le nucléaire sont à 0 ; l'hydraulique est à 100 %, avec une médiane de 24 gCO₂/kWh. La contribution de l'hydraulique est donc 100 % × 24 = 24, et le total est 24 gCO₂/kWh.

Pour l'annuel, je convertis en kg : 0,024 kgCO₂/kWh, que je multiplie par 8 760 heures dans une année et par la puissance de 1 kW : 0,024 × 8 760 × 1 = 210,24 kg CO₂ par an.

Pour les arbres, je divise par 25 kg absorbés par arbre et par an : 210,24 / 25 = 8,41, et j'arrondis à l'entier supérieur, donc 9 arbres. »

DÉTAILS TECHNIQUES :
- Constantes : HOURS_PER_YEAR = 24 × 365 = 8 760 ; KG_CO2_PER_TREE_PER_YEAR = 25.
- annual_kg = (total / 1000) × 8 760 × puissance ; trees = math.ceil(annual_kg / 25) si annual_kg > 0, sinon 0.
- La puissance est saisie dans un champ number ; une valeur négative ou non numérique est refusée et remplacée par 1 kW avec un message d'erreur.
- Le total est la somme des six contributions ; la part des émissions vaut contribution / total × 100.
- Vérifications : /resultat?entity=country|Albania&puissance=1 → 24,0 gCO₂/kWh ; 210,24 kg ; 9 arbres ; cas 404 et 400 testés ; rendu desktop et mobile vérifié.
- Limite : 1 kW en continu est une hypothèse pédagogique ; la consommation réelle d'un pays n'est pas dans le dataset.

TRANSITION :
« Je termine par le bilan et les perspectives. »

---

## Slide 12

TEMPS : 45 s, puis questions.

CE QUE JE DIS :
« En bilan : les jobs m'ont permis de couvrir toute la chaîne SQL, du SELECT au DDL/DML et à l'analyse. Le Big Job ajoute une base reproductible, une application Flask testée et un résultat vérifiable : pour l'Albanie, 210,24 kg de CO₂ par an et 9 arbres.

Les perspectives : passer à MySQL en production, utiliser des données plus récentes et la consommation réelle par pays, ajouter des sources et des comparaisons, et automatiser les tests avec pytest.

Merci — je suis prêt pour vos questions. »

QUESTIONS PROBABLES ET RÉPONSES :
- « Pourquoi SQLite et pas MySQL ? » → zéro configuration pour la démo ; SQL standard ; schema.sql fournit MySQL. Les 149 lignes ne justifient pas un serveur.
- « C'est quoi l'ETL ? » → lire le CSV, nettoyer (cp1252, virgules décimales, ligne vide), créer les tables et insérer ; le script est idempotent et se relance si le CSV change.
- « Pourquoi la médiane ? » → le GIEC donne des fourchettes min/médiane/max ; la médiane est robuste ; on peut tester min/max pour une analyse de sensibilité.
- « D'où vient 477,5 ? » → 0,407×820 + 0,216×490 + 0,041×740 + 0,162×24 + 0,060×41 + 0,106×12 = 477,54.
- « Est-ce les émissions totales d'un pays ? » → non, c'est une intensité par kWh ; l'annuel dépend de la puissance ; ce n'est pas un inventaire national.
- « Pourquoi 9 arbres et pas 8,41 ? » → les arbres sont entiers ; arrondi supérieur.
- « Comment avez-vous testé ? » → client de test Flask (200, 400, 404, puissance invalide), captures desktop/mobile, export PDF des slides.
- « Quelles limites ? » → données 2015, médianes, pas de cycle de vie complet, pourcentages non normalisés, hypothèse 1 kW continu.
- « RGPD ? » → dataset public, aucune donnée personnelle ; aucune collecte utilisateur.


---

## Mémo chiffres clés

| Élément | Valeur |
|---|---|
| Pays | 141 |
| Régions | 8 (dont la ligne « World ») |
| Sources | 6 : charbon, gaz, pétrole, hydraulique, renouvelable, nucléaire |
| Année des données | 2015 |
| Facteurs GIEC 2014 (gCO₂/kWh) | charbon 820 · gaz 490 · pétrole 740 · hydro 24 · renouvelable 41 · nucléaire 12 |
| Intensité mondiale | 477,54 gCO₂/kWh |
| Part du charbon | 40,7 % du mix → 69,9 % des émissions (×1,7) |
| Écart max/min | ×34,8 (Botswana 816,6 / Switzerland 23,5) |
| Pays ≥ 90 % bas carbone | 16 |
| Pays à plus de 50 % de charbon | 19 |
| Régions | South Asia 626,8 · East Asia & Pacific 585,1 · Middle East & North Afrika 555,9 · Sub-Saharan Africa 501,6 · North America 428,8 · Europe & Central 337,3 · Latin America & Caribbean 273,2 |
| Exemple Albanie | 24 gCO₂/kWh → 0,024 kg/kWh → 210,24 kg CO₂/an pour 1 kW → 9 arbres |

## Commandes utiles

```bash
cd big_job
python etl.py        # reconstruit carbonfootprint.db
python app.py        # lance l'application sur http://127.0.0.1:5000
```

Fichiers : `Jobs/job1.sql` … `job9.sql` · `big_job/etl.py` · `big_job/app.py` ·
`big_job/schema.sql` · `big_job/analysis.sql` · `big_job/templates/` ·
`big_job/static/style.css`.
