SELECT country FROM world WHERE population > (SELECT population FROM world WHERE name = 'Russia');

SELECT country FROM world WHERE region LIKE '%Europe%' AND GDP > (
    SELECT GDP 
    FROM world 
    WHERE name = 'Italy');

SELECT country FROM world WHERE population > (
    SELECT population 
    FROM world 
    WHERE name = 'England'
) AND population < (
    SELECT population 
    FROM world 
    WHERE name = 'Germany'
);

SELECT name, 
       ROUND(population / (SELECT population FROM world WHERE name = 'Germany') * 100, 0) AS pourcentage
FROM world
WHERE region = 'Europe';

SELECT region, name, area FROM world WHERE area = (SELECT MAX(area) FROM world);

SELECT region FROM world GROUP BY region HAVING MAX(population) > 25000000;
