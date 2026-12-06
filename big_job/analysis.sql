-- Big Job — Question 3
-- Analyse exploratoire de la base CarbonFootprint.
--
-- Facteurs d'émission médians du GIEC (2014), en gCO2/kWh :
--   Charbon               820
--   Gaz naturel           490
--   Pétrole               740
--   Hydraulique            24
--   Renouvelable (solaire) 41
--   Nucléaire              12
--
-- Contribution d'une source = (% d'utilisation / 100) × médiane de la source.
-- Intensité d'un pays / d'une région = somme des contributions des 6 sources.

-- 1. Mix électrique mondial (agrégat « World »).
SELECT coal AS charbon_pct,
       gas AS gaz_pct,
       oil AS petrole_pct,
       hydro AS hydro_pct,
       renewable AS renouvelable_pct,
       nuclear AS nucleaire_pct
FROM World
WHERE region_name = 'World';

-- 2. Intensité carbone pondérée de chaque pays.
SELECT country_name AS pays,
       ROUND((coal * 820 + gas * 490 + oil * 740
              + hydro * 24 + renewable * 41 + nuclear * 12) / 100.0, 2) AS intensite_gco2_kwh
FROM Country
ORDER BY intensite_gco2_kwh DESC;

-- 3. Les 10 pays les plus intenses en carbone.
SELECT country_name AS pays,
       ROUND((coal * 820 + gas * 490 + oil * 740
              + hydro * 24 + renewable * 41 + nuclear * 12) / 100.0, 2) AS intensite_gco2_kwh
FROM Country
ORDER BY intensite_gco2_kwh DESC
LIMIT 10;

-- 4. Les 10 pays les moins intenses en carbone.
SELECT country_name AS pays,
       ROUND((coal * 820 + gas * 490 + oil * 740
              + hydro * 24 + renewable * 41 + nuclear * 12) / 100.0, 2) AS intensite_gco2_kwh
FROM Country
ORDER BY intensite_gco2_kwh ASC
LIMIT 10;

-- 5. Intensité carbone moyenne par région du monde.
SELECT region_name AS region,
       ROUND((coal * 820 + gas * 490 + oil * 740
              + hydro * 24 + renewable * 41 + nuclear * 12) / 100.0, 2) AS intensite_gco2_kwh
FROM World
WHERE region_name <> 'World'
ORDER BY intensite_gco2_kwh DESC;

-- 6. Part du charbon dans les émissions mondiales de l'électricité.
SELECT ROUND(
           coal * 820
           / (coal * 820 + gas * 490 + oil * 740
              + hydro * 24 + renewable * 41 + nuclear * 12) * 100,
           1
       ) AS part_charbon_emissions_pct
FROM World
WHERE region_name = 'World';

-- 7. Pays produisant au moins 90 % de leur électricité sans combustion fossile.
SELECT country_name AS pays,
       ROUND(hydro + renewable + nuclear, 1) AS part_bas_carbone_pct
FROM Country
WHERE hydro + renewable + nuclear >= 90
ORDER BY part_bas_carbone_pct DESC;

-- 8. Pays dépendant du charbon pour plus de la moitié de leur électricité.
SELECT country_name AS pays, coal AS charbon_pct
FROM Country
WHERE coal > 50
ORDER BY coal DESC;

-- 9. Contributions des six sources au mix électrique mondial (gCO2/kWh).
SELECT 'Charbon' AS source, ROUND(coal * 820 / 100.0, 1) AS contribution
FROM World WHERE region_name = 'World'
UNION ALL
SELECT 'Gaz naturel', ROUND(gas * 490 / 100.0, 1)
FROM World WHERE region_name = 'World'
UNION ALL
SELECT 'Pétrole', ROUND(oil * 740 / 100.0, 1)
FROM World WHERE region_name = 'World'
UNION ALL
SELECT 'Hydraulique', ROUND(hydro * 24 / 100.0, 1)
FROM World WHERE region_name = 'World'
UNION ALL
SELECT 'Renouvelable', ROUND(renewable * 41 / 100.0, 1)
FROM World WHERE region_name = 'World'
UNION ALL
SELECT 'Nucléaire', ROUND(nuclear * 12 / 100.0, 1)
FROM World WHERE region_name = 'World'
ORDER BY contribution DESC;

-- 10. Part (%) de chaque source dans les émissions totales de CO2, pour tous
--     les pays de la table Country.
WITH contributions AS (
    SELECT country_name,
           coal * 820      AS coal_c,
           gas * 490       AS gas_c,
           oil * 740       AS oil_c,
           hydro * 24      AS hydro_c,
           renewable * 41  AS renewable_c,
           nuclear * 12    AS nuclear_c,
           coal * 820 + gas * 490 + oil * 740
           + hydro * 24 + renewable * 41 + nuclear * 12 AS total_c
    FROM Country
)
SELECT country_name AS pays,
       ROUND(coal_c      / NULLIF(total_c, 0) * 100, 1) AS charbon_pct,
       ROUND(gas_c       / NULLIF(total_c, 0) * 100, 1) AS gaz_pct,
       ROUND(oil_c       / NULLIF(total_c, 0) * 100, 1) AS petrole_pct,
       ROUND(hydro_c     / NULLIF(total_c, 0) * 100, 1) AS hydro_pct,
       ROUND(renewable_c / NULLIF(total_c, 0) * 100, 1) AS renouvelable_pct,
       ROUND(nuclear_c   / NULLIF(total_c, 0) * 100, 1) AS nucleaire_pct
FROM contributions
ORDER BY pays;
