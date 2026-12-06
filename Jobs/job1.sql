SELECT population FROM world WHERE country = 'Germany';

SELECT name, population FROM world WHERE country = 'Sweden' AND country = 'Norway' AND country = 'Denmark';

SELECT country FROM world WHERE area (sq. mi.) > 200000 AND area (sq. mi.) < 300000;