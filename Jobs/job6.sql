SELECT SUM(population) AS total_population FROM world;

SELECT region, SUM(population) AS total_population_by_region FROM world GROUP BY region;

SELECT GDP AS total_population_by_region FROM world GROUP BY region;

SELECT GDP AS total_population_in_Africa FROM world WHERE continent = 'Africa';

SELECT SUM(Area) AS total_country_area_over_1000000 FROM world WHERE Area > 1000000;

SELECT SUM(Population) AS total_population_in_3_countries FROM world WHERE Name IN ('Estonia', 'Latvia', 'Lithuania');

SELECT SUM(number_of_countries_by_region) AS total_number_of_countries_by_region FROM world GROUP BY region;

SELECT SUM(Population) AS total_population_over_100000000 FROM world GROUP BY region WHERE Population > 100000000;