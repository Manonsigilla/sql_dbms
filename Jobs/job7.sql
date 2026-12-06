-- Job 7 - Base de données UEFA EURO 2012 (tables game, goal, eteam)

-- 1. Cardinalités du schéma relationnel :
--    game (1,1) <-plays in-> (0,n) eteam : un match oppose exactement une équipe en team1
--        et une équipe en team2 ; une équipe joue 0 ou plusieurs matchs.
--    game (1,1) <-scored in-> (0,n) goal : un but est marqué dans exactement un match ;
--        un match comporte 0 ou plusieurs buts.
--    eteam (1,1) <-scored for-> (0,n) goal : un but est marqué pour exactement une équipe ;
--        une équipe peut marquer 0 ou plusieurs buts.

-- 2. Numéro de match et nom du joueur pour tous les buts marqués par l'Allemagne.
SELECT matchid, player FROM goal WHERE teamid = 'GER';

-- 3. Colonnes id, stadium, team1, team2 du match dont l'id est 1012.
SELECT id, stadium, team1, team2 FROM game WHERE id = 1012;

-- 4. player, teamid, stadium et mdate de chaque but allemand.
SELECT player, teamid, stadium, mdate
FROM game JOIN goal ON (id = matchid)
WHERE teamid = 'GER';

-- 5. team1, team2 et player pour chaque but marqué par un joueur appelé Mario.
SELECT team1, team2, player
FROM game JOIN goal ON (id = matchid)
WHERE player LIKE 'Mario%';

-- 6. Jointure de la table goal et de la table eteam sur les clés id - teamid.
SELECT *
FROM goal JOIN eteam ON (teamid = id);

-- 7. player, teamid, coach, gtime pour tous les buts marqués dans les 10 premières minutes.
SELECT player, teamid, coach, gtime
FROM goal JOIN eteam ON (teamid = id)
WHERE gtime <= 10;

-- 8. Dates des matchs et nom de l'équipe dont "Fernando Santos" était le coach de team1.
SELECT mdate, teamname
FROM game JOIN eteam ON (team1 = eteam.id)
WHERE coach = 'Fernando Santos';

-- 9. Liste des joueurs pour chaque but marqué dans un match dont le stade est "National Stadium, Warsaw".
SELECT player
FROM goal JOIN game ON (matchid = id)
WHERE stadium = 'National Stadium, Warsaw';

-- 10. Nombre total de buts marqués pour chaque équipe de la table goal.
SELECT teamid, COUNT(*) AS total_goals
FROM goal
GROUP BY teamid;

-- 11. Stades et nombre de buts marqués dans chacun des stades (jointure game-goal).
SELECT stadium, COUNT(*) AS total_goals
FROM game JOIN goal ON (id = matchid)
GROUP BY stadium;

-- 12. Pour chaque match où la France a marqué : id du match, date et nombre de buts marqués par "FRA".
SELECT id, mdate, COUNT(*) AS goals_by_FRA
FROM game JOIN goal ON (id = matchid)
WHERE teamid = 'FRA'
GROUP BY id, mdate;
