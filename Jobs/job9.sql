-- Job 9 - Analyse de la table world (insights sur des variables peu étudiées)
--
-- Préparation des données : le CSV fourni (data/world.csv) utilise la virgule
-- comme séparateur décimal et des noms de colonnes avec espaces/parentheses.
-- Les requêtes ci-dessous supposent une table `world` importée avec des
-- colonnes nettoyées, nommées ainsi :
--   country, region, population, area, density, coastline, net_migration,
--   infant_mortality, gdp, literacy, phones, arable, crops, other, climate,
--   birthrate, deathrate, agriculture, industry, service

-- 1. LITERACY - Les 10 pays les moins alphabétisés (et leur PIB/habitant).
SELECT country, region, literacy, gdp
FROM world
WHERE literacy IS NOT NULL
ORDER BY literacy ASC
LIMIT 10;

-- 2. LITERACY / GDP - PIB moyen selon le niveau d'alphabétisation.
SELECT CASE
           WHEN literacy < 50               THEN 'Faible (< 50%)'
           WHEN literacy BETWEEN 50 AND 79.9 THEN 'Moyen (50-80%)'
           WHEN literacy >= 80              THEN 'Élevé (>= 80%)'
       END AS niveau_alphabetisation,
       COUNT(*) AS nombre_pays,
       ROUND(AVG(gdp), 0) AS pib_moyen
FROM world
WHERE literacy IS NOT NULL AND gdp IS NOT NULL
GROUP BY niveau_alphabetisation
ORDER BY pib_moyen ASC;

-- 3. INFANT MORTALITY - Les 10 pays avec la plus forte mortalité infantile.
SELECT country, region, infant_mortality
FROM world
ORDER BY infant_mortality DESC
LIMIT 10;

-- 4. INFANT MORTALITY - Mortalité infantile moyenne par région.
SELECT region,
       COUNT(*) AS nombre_pays,
       ROUND(AVG(infant_mortality), 2) AS mortalite_moyenne
FROM world
GROUP BY region
HAVING COUNT(*) >= 3
ORDER BY mortalite_moyenne DESC;

-- 5. BIRTHRATE / DEATH RATE - Croissance naturelle (natalité - mortalité).
SELECT country,
       birthrate,
       deathrate,
       ROUND(birthrate - deathrate, 2) AS croissance_naturelle
FROM world
ORDER BY croissance_naturelle DESC
LIMIT 10;

-- 6. BIRTHRATE / DEATH RATE - Nombre de pays en croissance vs en déclin.
SELECT SUM(birthrate > deathrate) AS pays_en_croissance,
       SUM(birthrate < deathrate) AS pays_en_declin,
       SUM(birthrate = deathrate) AS pays_stables
FROM world;

-- 7. NET MIGRATION - Les 10 pays avec le solde migratoire le plus positif.
SELECT country, region, net_migration
FROM world
ORDER BY net_migration DESC
LIMIT 10;

-- 8. NET MIGRATION - Les 10 pays avec le solde migratoire le plus négatif.
SELECT country, region, net_migration
FROM world
ORDER BY net_migration ASC
LIMIT 10;

-- 9. ARABLE / CROPS - Les 10 pays avec la plus grande part de terres arables.
SELECT country, region, arable, crops
FROM world
ORDER BY arable DESC
LIMIT 10;

-- 10. SERVICE - Les pays dont l'économie est la plus orientée services.
SELECT country, region, service, gdp
FROM world
WHERE service IS NOT NULL
ORDER BY service DESC
LIMIT 10;

-- 11. CLIMATE - Répartition des pays par zone climatique et indicateurs moyens.
SELECT climate,
       COUNT(*) AS nombre_pays,
       ROUND(AVG(gdp), 0) AS pib_moyen,
       ROUND(AVG(literacy), 1) AS alphabetisation_moyenne
FROM world
WHERE climate IS NOT NULL
GROUP BY climate
ORDER BY nombre_pays DESC;

-- 12. COASTLINE - Comparaison pays enclavés (sans côte) et pays côtiers.
SELECT CASE WHEN coastline = 0 THEN 'Enclavé' ELSE 'Côtier' END AS type_pays,
       COUNT(*) AS nombre_pays,
       ROUND(AVG(gdp), 0) AS pib_moyen,
       ROUND(AVG(literacy), 1) AS alphabetisation_moyenne
FROM world
WHERE coastline IS NOT NULL
GROUP BY type_pays;

-- 13. PHONES - Les 10 pays les mieux équipés en téléphonie (pour 1000 hab.).
SELECT country, region, phones, gdp
FROM world
ORDER BY phones DESC
LIMIT 10;

-- 14. STRUCTURE ÉCONOMIQUE - Répartition moyenne agriculture/industrie/services par région.
SELECT region,
       ROUND(AVG(agriculture), 3) AS agriculture_moyenne,
       ROUND(AVG(industry), 3)    AS industrie_moyenne,
       ROUND(AVG(service), 3)     AS services_moyens
FROM world
GROUP BY region
ORDER BY services_moyens DESC;
