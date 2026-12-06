# Veille technologique

<u>A. Qu'est-ce qu'une donnée ? Sous quelle forme peut-elle se présenter ?</u>

Une donnée est un ensemble d'informations qui peut être collectée, stockée et utilisée pour prendre des décisions ou pour constituer un savoir. Elle peut se présenter sous différentes formes :
- **Donnée brute** : Il s'agit de données non traitées, telles que des chiffres, des textes ou des images, qui n'ont pas encore été analysées ou interprétées.
- **Donnée structurée** : Ce sont des données organisées dans un format spécifique, comme des bases de données relationnelles, où chaque élément est clairement défini et peut être facilement recherché.
- **Donnée non structurée** : Ce sont des données qui ne suivent pas un format prédéfini, comme des emails, des vidéos, des publications sur les réseaux sociaux ou des documents texte. Elles nécessitent souvent un traitement supplémentaire pour être analysées.

<u>C. Donnez et expliquez les critères de mesure de qualité des données.</u>

Les critères de mesure de qualité des données sont essentiels pour évaluer leur fiabilité et leur utilité. Voici quelques-uns des principaux critères :
1. **Exactitude** : La précision des données par rapport à la réalité. Des données exactes reflètent fidèlement les faits ou les événements qu'elles représentent.
2. **Complétude** : La mesure dans laquelle toutes les informations nécessaires sont présentes. Des données complètes contiennent toutes les valeurs attendues et ne présentent pas de lacunes.
3. **Cohérence** : La compatibilité des données entre elles. Des données cohérentes ne contiennent pas de contradictions et respectent les règles de validation établies.
4. **Actualité** : La pertinence temporelle des données. Des données actuelles sont à jour et reflètent les conditions ou les événements récents.
5. **Fiabilité** : La confiance que l'on peut avoir dans les données. Des données fiables proviennent de sources crédibles et sont obtenues par des méthodes rigoureuses.

<u>C. Définissez et comparez les notions de Data Lake, Data Warehouse et Lake House. Illustrez les différences à l'aide de schémas.</u>

1. **Data Lake** : Un Data Lake est un système de stockage qui permet de conserver de grandes quantités de données brutes, structurées et non structurées, dans leur format d'origine. Il est conçu pour être flexible et scalable, permettant aux utilisateurs de stocker des données provenant de diverses sources sans avoir à les transformer immédiatement. Les Data Lakes sont souvent utilisés pour l'analyse avancée et le machine learning.
2. **Data Warehouse** : Un Data Warehouse est un système de stockage de données structuré et optimisé pour l'analyse et le reporting. Il intègre des données provenant de différentes sources, les transforme et les organise dans un format cohérent, facilitant ainsi l'accès et l'analyse par les utilisateurs. Les Data Warehouses sont généralement utilisés pour les rapports d'entreprise et les analyses décisionnelles.
3. **Lake House** : Le Lake House est une architecture hybride qui combine les avantages des Data Lakes et des Data Warehouses. Il permet de stocker des données brutes dans un Data Lake tout en offrant des fonctionnalités de traitement et d'analyse similaires à celles d'un Data Warehouse. Le Lake House vise à fournir une solution unifiée pour la gestion des données, permettant aux utilisateurs de bénéficier à la fois de la flexibilité du Data Lake et de la structure du Data Warehouse.

![Tableau comparatif](/images/data-warehouse-vs-data-lake-vs-data-lakehouse.png)

<u>D. Donnez une définition et des exemples de systèmes de gestion de bases de données avec des illustrations.</u>

Un système de gestion de bases de données (SGBD) est un logiciel qui permet de créer, gérer et manipuler des bases de données. Il fournit une interface pour les utilisateurs afin qu'ils puissent stocker, organiser, récupérer et mettre à jour les données.

**SGBD relationnels (RDBMS) :** Ces systèmes utilisent des tables pour organiser les données et permettent des relations entre elles. Exemples : MySQL, PostgreSQL, Oracle Database.

Illustrations de structure de tableau relationnel :
```
ID | Nom      | Âge | Ville
1  | Alice    | 30  | Paris
2  | Bob      | 25  | Lyon
3  | Charlie  | 35  | Marseille
```

**SGBD NoSQL :** Ces systèmes sont conçus pour gérer des données non structurées ou semi-structurées et sont souvent utilisés pour des applications nécessitant une grande scalabilité. Exemples : MongoDB, Cassandra, Redis.

Illustrations de structure de document NoSQL (MongoDB) :
```json
{
  "_id": "1",
  "nom": "Alice",
  "âge": 30,
  "ville": "Paris"
}
{
  "_id": "2",
  "nom": "Bob",
  "âge": 25,
  "ville": "Lyon"
}
{
  "_id": "3",
  "nom": "Charlie",
  "âge": 35,
  "ville": "Marseille"
}
```

**SGBD hiérarchiques :** Ces systèmes organisent les données sous forme d'une structure arborescente, où chaque enregistrement a un parent et peut avoir plusieurs enfants. Exemples : IBM Information Management System (IMS).

Illustrations de structure hiérarchique :
```
Racine
 ├── Département A
 │   ├── Employé 1
 │   └── Employé 2
 └── Département B
     ├── Employé 3
     └── Employé 4
```

**SGBD réseau :** Ces systèmes permettent des relations complexes entre les données, où un enregistrement peut avoir plusieurs parents et enfants. Exemples : Integrated Data Store (IDS).

Illustrations de structure réseau :
```
   [ Fournisseur A ] ──┐
                       ▼
                   [ Produit ]
                       ▲
   [ Fournisseur B ] ──┘
```

**SGBD orientés objets :** Ces systèmes permettent de stocker des données sous forme d'objets, similaires à ceux utilisés dans la programmation orientée objet. Exemples : ObjectDB, db4o.

Illustrations de structure orientée objet :
```java
class Employe {
    String nom;
    int age;
    String ville;

    Employe(String nom, int age, String ville) {
        this.nom = nom;
        this.age = age;
        this.ville = ville;
    }
}
```

<u>E. Qu'est-ce qu'une base de données relationnelle ? Qu'est-ce qu'une base de données non relationnelle ? Donnez la différence entre les deux avec des exemples d'applications.</u>

Une **base de données relationnelle** (RDB) est un type de base de données qui organise les données sous forme de tables composées de lignes et de colonnes. Chaque table représente une entité, et les relations entre ces entités sont établies à l'aide de clés primaires et étrangères. Les bases de données relationnelles utilisent le langage SQL (Structured Query Language) pour interagir avec les données. Exemples d'applications : systèmes de gestion d'entreprise, applications bancaires, systèmes de réservation.

Une **base de données non relationnelle** (NoSQL) est un type de base de données qui ne suit pas le modèle relationnel traditionnel. Elle est conçue pour gérer des données non structurées ou semi-structurées et est souvent utilisée pour des applications nécessitant une grande scalabilité. Exemples d'applications : réseaux sociaux, applications web, systèmes de recommandation.

**Différences principales :**
| Critère                  | Base de données relationnelle (RDB) | Base de données non relationnelle (NoSQL) |
|---------------------------|-------------------------------------|-------------------------------------------|
| Structure des données     | Tables avec lignes et colonnes      | Documents, paires clé-valeur, graphes, colonnes |
| Langage de requête        | SQL                                 | Varie selon le type (ex., MongoDB utilise un langage de requête spécifique) |
| Scalabilité               | Verticale (ajout de ressources à un seul serveur) | Horizontale (ajout de serveurs supplémentaires) |
| Flexibilité                | Moins flexible, nécessite un schéma défini | Plus flexible, schéma dynamique |

<u>F. Définissez les notions de clé étrangère et clé primaire.</u>

Une **clé primaire** est un attribut ou un ensemble d'attributs qui identifie de manière unique chaque enregistrement dans une table. Elle doit être unique et non nulle.

Une **clé étrangère** est un attribut ou un ensemble d'attributs qui fait référence à la clé primaire d'une autre table. Elle est utilisée pour établir une relation entre deux tables.

**Exemple :**

Table "Employés" :
```
ID_Employe (clé primaire) | Nom | Département_ID (clé étrangère)
1                          | Alice | 101
2                          | Bob   | 102
```

Table "Départements" :
```
ID_Departement (clé primaire) | Nom_Departement
101                            | Ressources Humaines
102                            | Informatique
```

<u>G. Quelles sont les propriétés ACID ?</u>

Les propriétés ACID sont un ensemble de principes qui garantissent la fiabilité des transactions dans les bases de données relationnelles. Elles sont essentielles pour assurer l'intégrité des données lors des opérations de lecture et d'écriture. Les quatre propriétés ACID sont :
1. **Atomicité (Atomicity)** : Une transaction est considérée comme une unité indivisible. Elle doit être entièrement exécutée ou pas du tout. Si une partie de la transaction échoue, toutes les modifications effectuées sont annulées.
2. **Cohérence (Consistency)** : Une transaction doit amener la base de données d'un état valide à un autre état valide. Les règles et contraintes de la base de données doivent être respectées avant et après la transaction.
3. **Isolation (Isolation)** : Les transactions concurrentes doivent être isolées les unes des autres. Les modifications effectuées par une transaction ne doivent pas être visibles par d'autres transactions jusqu'à ce qu'elles soient terminées.
4. **Durabilité (Durability)** : Une fois qu'une transaction est validée (commit), ses modifications sont permanentes et doivent être conservées même en cas de panne du système ou de défaillance matérielle.

<u>H. Définissez les méthodes Merise et UML. Quelles sont leur utilité dans le monde de l'informatique ? Donnez des cas précis d'utilisation avec des schémas.</u>

**Merise** Methode d’Etudes et de Réalisation Informatique pour les Systèmes d’Entreprise, c'est une méthode d'analyse et de conception des systèmes d'information qui se concentre sur la modélisation des données et des traitements. Elle utilise des diagrammes pour représenter les entités, les relations et les flux de données dans un système. Merise est particulièrement utile pour la conception de bases de données relationnelles et pour la gestion de projets informatiques. Son utilité dans le monde informatique réside dans sa capacité à structurer et à organiser les informations de manière claire, facilitant ainsi la communication entre les développeurs, les analystes et les utilisateurs finaux.

Exemple d'utilisation de Merise :
![Diagramme Merise](/images/canvas.png)

Source : https://www.uv.es/nemiche/cursos/polycopies/5%20Merise.pdf

**UML** (Unified Modeling Language) est un langage de modélisation standardisé utilisé pour représenter graphiquement les différents aspects d'un système informatique. Il permet de visualiser la structure, le comportement et l'interaction des éléments d'un système. UML est largement utilisé dans le développement logiciel pour la conception, l'analyse et la documentation des systèmes informatiques. Son utilité réside dans sa capacité à fournir une représentation visuelle des systèmes complexes, facilitant ainsi la compréhension et la communication entre les parties prenantes.

Exemple d'utilisation d'UML :
```
 (●) Début du processus
  │
 [Vérifier la disponibilité du produit]
  │
  ▼
  ◆  (Condition : Le produit est-il en stock ?)
  │
  ├─── [Non] ──► [Notifier le client : Rupture de stock] ──► (◎) Fin (Échec)
  │
  └─── [Oui] ──► [Débiter la carte bancaire]
                  │
                  ▼
                  ◆  (Condition : Le paiement est-il accepté ?)
                  │
                  ├─── [Non] ──► [Annuler la commande] ──► (◎) Fin (Échec)
                  │
                  └─── [Oui]
                        │
                        ▼  ====== BARRE DE SYNCHRONISATION (FORK - Actions en parallèle) ======
                        ┬───────────────────────────────────┬
                        │                                   │
                        ▼                                   ▼
              [Préparer le colis]                  [Envoyer la facture par e-mail]
                        │                                   │
                        ▼                                   ▼
                        ┴───────────────────────────────────┴
                        ▼  ====== BARRE DE SYNCHRONISATION (JOIN - Attendre les deux) ======
                        │
                  [Expédier le colis]
                        │
                        ▼
                       (◎) Fin du processus (Succès)
```

<u>I. Définissez le langage SQL. Donnez les commandes les plus utilisées de ce langage et les différentes jointures qu'il est possible de faire.</u>

Le langage SQL (Structured Query Language) est un langage de programmation utilisé pour gérer et manipuler des bases de données relationnelles. Il permet de créer, lire, mettre à jour et supprimer des données dans une base de données. SQL est également utilisé pour définir la structure des bases de données et pour contrôler l'accès aux données.

Les commandes les plus utilisées en SQL sont :
- **SELECT** : Utilisée pour récupérer des données d'une ou plusieurs tables.
- **INSERT** : Utilisée pour ajouter de nouvelles lignes dans une table.
- **UPDATE** : Utilisée pour modifier les données existantes dans une table.
- **DELETE** : Utilisée pour supprimer des lignes d'une table.
- **CREATE TABLE** : Utilisée pour créer une nouvelle table dans la base de données.
- **ALTER TABLE** : Utilisée pour modifier la structure d'une table existante.
- **DROP TABLE** : Utilisée pour supprimer une table de la base de données.
- **JOIN** : Utilisée pour combiner des lignes de deux ou plusieurs tables en fonction d'une condition de correspondance.
- **WHERE** : Utilisée pour filtrer les résultats d'une requête en fonction de conditions spécifiques.
- **GROUP BY** : Utilisée pour regrouper les résultats d'une requête en fonction d'une ou plusieurs colonnes.
- **ORDER BY** : Utilisée pour trier les résultats d'une requête en fonction d'une ou plusieurs colonnes.
- **HAVING** : Utilisée pour filtrer les groupes de résultats après un regroupement avec GROUP BY.
- **DISTINCT** : Utilisée pour éliminer les doublons dans les résultats d'une requête.
- **LIMIT** : Utilisée pour limiter le nombre de résultats retournés par une requête.
- **UNION** : Utilisée pour combiner les résultats de deux ou plusieurs requêtes SELECT en un seul ensemble de résultats.
- **EXPLAIN** : Utilisée pour obtenir des informations sur la manière dont une requête SQL sera exécutée par le moteur de base de données.
- **TRUNCATE** : Utilisée pour supprimer toutes les lignes d'une table sans enregistrer les suppressions individuellement.
- **INDEX** : Utilisée pour créer un index sur une ou plusieurs colonnes d'une table afin d'améliorer les performances des requêtes.

Les différentes jointures possibles en SQL sont :
- **INNER JOIN** : Retourne les lignes qui ont des correspondances dans les deux tables.
- **LEFT JOIN (ou LEFT OUTER JOIN)** : Retourne toutes les lignes de la table de gauche et les lignes correspondantes de la table de droite. Si aucune correspondance n'est trouvée, les colonnes de la table de droite contiennent des valeurs NULL.
- **RIGHT JOIN (ou RIGHT OUTER JOIN)** : Retourne toutes les lignes de la table de droite et les lignes correspondantes de la table de gauche. Si aucune correspondance n'est trouvée, les colonnes de la table de gauche contiennent des valeurs NULL.
- **FULL JOIN (ou FULL OUTER JOIN)** : Retourne toutes les lignes lorsque qui il y a une correspondance dans l'une ou l'autre des tables. Les lignes sans correspondance dans l'une des tables contiennent des valeurs NULL pour les colonnes de cette table.
- **CROSS JOIN** : Retourne le produit cartésien des deux tables, c'est-à-dire toutes les combinaisons possibles de lignes entre les deux tables.
- **SELF JOIN** : Une jointure d'une table avec elle-même, utilisée pour comparer les lignes de la même table.
- **NATURAL JOIN** : Une jointure qui combine les tables en utilisant toutes les colonnes ayant le même nom et le même type de données dans les deux tables.
- **JOIN avec condition** : Une jointure qui utilise une condition spécifique pour combiner les tables, souvent utilisée avec des clauses ON ou USING pour définir les critères de correspondance entre les colonnes des tables.
- **ANTI JOIN** : Une jointure qui retourne les lignes de la première table qui n'ont pas de correspondance dans la deuxième table. Elle est souvent utilisée pour identifier les enregistrements exclusifs à une table par rapport à une autre.
- **SEMI JOIN** : Une jointure qui retourne les lignes de la première table qui ont au moins une correspondance dans la deuxième table, mais ne retourne pas les colonnes de la deuxième table. Elle est souvent utilisée pour vérifier l'existence de correspondances sans récupérer les données de la table jointe.
- **OUTER JOIN avec condition** : Une jointure qui combine les fonctionnalités des jointures LEFT, RIGHT et FULL OUTER JOIN avec des conditions spécifiques pour filtrer les résultats en fonction de critères définis par l'utilisateur.
- **JOIN avec agrégation** : Une jointure qui combine les tables et applique des fonctions d'agrégation (comme SUM, AVG, COUNT) sur les résultats, permettant de résumer ou de calculer des statistiques à partir des données combinées.
- **JOIN avec sous-requêtes** : Une jointure qui utilise des sous-requêtes pour filtrer ou transformer les données avant de les combiner, permettant des analyses plus complexes et des relations conditionnelles entre les tables.
- **JOIN avec CTE (Common Table Expressions)** : Une jointure qui utilise des expressions de table communes pour créer des résultats temporaires pouvant être référencés dans la requête principale, facilitant la lecture et la gestion des requêtes complexes.

## <u>J. En plus des recherches et exercices demandés, vous devez accompagner chaque réponse ou livrable d'une explication claire et imagée destinée à un public non initié.</u>

    - Vous devez utiliser des métaphores simples, des exemples du quotidien et des schémas visuels pour expliquer chaque notion (ex. Comparer une base de données à une bibliothèque, une clé primaire à un numéro de carte d'identité, etc.).
    - Les termes techniques doivent être définis dans un lexique simplifié en fin de document, afin de rendre le contenu accessible à toute personne ne disposant pas de connaissances préalables en informatique ou en bases de données.
    - Cette approche vise à rendre la donnée, les systèmes de gestion et le SQL compréhensibles même pour un lecteur qui n'a jamais manipulé ce type de concepts.


## <u>K. Lexique simplifié des termes techniques</u>

- **Donnée** : Une information collectée qui peut être utilisée pour prendre des décisions.
- **Donnée brute** : Des informations non traitées, comme des chiffres ou des textes, qui n'ont pas encore été analysées.
- **Donnée structurée** : Des informations organisées dans un format spécifique, comme des tableaux.
- **Donnée non structurée** : Des informations qui ne suivent pas un format prédéfini, comme des emails ou des vidéos.
- **Data Lake** : Un grand espace de stockage pour conserver toutes sortes de données, brutes ou organisées.
- **Data Warehouse** : Un espace de stockage pour les données organisées et prêtes à être analysées.
- **Lake House** : Une combinaison de Data Lake et Data Warehouse, offrant à la fois flexibilité et structure pour la gestion des données.
- **SGBD (Système de Gestion de Bases de Données)** : Un logiciel qui permet de créer, gérer et manipuler des bases de données.
- **Base de données relationnelle (RDB)** : Une base de données qui organise les données sous forme de tables avec des relations entre elles.
- **Base de données non relationnelle (NoSQL)** : Une base de données qui ne suit pas le modèle relationnel traditionnel et est conçue pour gérer des données non structurées ou semi-structurées.
- **Clé primaire** : Un identifiant unique pour chaque enregistrement dans une table.
- **Clé étrangère** : Un identifiant qui fait référence à la clé primaire d'une autre table pour établir une relation entre les deux.
- **Propriétés ACID** : Un ensemble de principes garantissant la fiabilité des transactions dans les bases de données relationnelles.
- **Merise** : Une méthode d'analyse et de conception des systèmes d'information, utilisant des diagrammes pour représenter les entités et les relations.
- **UML (Unified Modeling Language)** : Un langage de modélisation standardisé utilisé pour représenter graphiquement les différents aspects d'un système informatique.
- **SQL (Structured Query Language)** : Un langage de programmation utilisé pour gérer et manipuler des bases de données relationnelles.
- **Jointure** : Une opération qui combine des lignes de deux ou plusieurs tables en fonction d'une condition de correspondance.