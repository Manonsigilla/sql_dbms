SELECT winner FROM nobel WHERE yr = 1986;

SELECT winner FROM nobel WHERE yr = 1967 AND subject = 'Literature';

SELECT yr, subject FROM nobel WHERE winner = 'Albert Einstein';

SELECT yr, subject, winner FROM nobel WHERE subject = 'Literature' AND yr between 1980 AND 1989;

SELECT winner FROM nobel WHERE subject = 'Mathematics';
Il y en a 0, ça nexiste pas de prix Nobel en mathématiques.