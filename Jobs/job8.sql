-- Job 8 - Base de données SomeCompany (tables Employees, Departments, Projects)

-- 1. Création de la base de données (uniquement si elle n'existe pas déjà).
CREATE DATABASE IF NOT EXISTS SomeCompany;
USE SomeCompany;

-- 2. Table Employees.
--    La contrainte de clé étrangère est ajoutée après la création de Departments
--    (les deux tables se référencent mutuellement).
CREATE TABLE Employees (
    employee_id   INT PRIMARY KEY,
    first_name    VARCHAR(50) NOT NULL,
    last_name     VARCHAR(50) NOT NULL,
    birthdate     DATE,
    position      VARCHAR(100),
    department_id INT
);

-- 3. Table Departments.
CREATE TABLE Departments (
    department_id   INT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL,
    department_head INT,
    location        VARCHAR(100)
);

-- Clés étrangères (après création des deux tables).
ALTER TABLE Employees
    ADD CONSTRAINT fk_employees_department
    FOREIGN KEY (department_id) REFERENCES Departments(department_id);

ALTER TABLE Departments
    ADD CONSTRAINT fk_departments_head
    FOREIGN KEY (department_head) REFERENCES Employees(employee_id);

-- Données initiales des départements (les responsables sont affectés après
-- l'insertion des employés).
INSERT INTO Departments (department_id, department_name, department_head, location) VALUES
    (1, 'IT',                NULL, 'Headquarters'),
    (2, 'Project Management', NULL, 'Branch Office West'),
    (3, 'Human Resources',    NULL, 'Branch Office East');

-- 4. Insertion de nouveaux employés.
INSERT INTO Employees (employee_id, first_name, last_name, birthdate, position, department_id) VALUES
    (1, 'John',   'Doe',      '1990-05-15', 'Software Engineer',       1),
    (2, 'Jane',   'Smith',    '1985-08-20', 'Project Manager',         2),
    (3, 'Mike',   'Johnson',  '1992-03-10', 'Data Analyst',            1),
    (4, 'Emily',  'Brown',    '1988-12-03', 'UX Designer',             1),
    (5, 'Alex',   'Williams', '1995-06-28', 'Software Developer',      1),
    (6, 'Sarah',  'Miller',   '1987-09-18', 'HR Specialist',           3),
    (7, 'Ethan',  'Clark',    '1991-02-14', 'Database Administrator',  1),
    (8, 'Olivia', 'Garcia',   '1984-07-22', 'Marketing Manager',       2),
    (9, 'Emilia', 'Clark',    '1986-01-12', 'HR Manager',              3);

-- Affectation des managers de chaque département.
UPDATE Departments SET department_head = 1 WHERE department_id = 1; -- IT
UPDATE Departments SET department_head = 2 WHERE department_id = 2; -- Project Management
UPDATE Departments SET department_head = 6 WHERE department_id = 3; -- Human Resources

-- 5. Nom et poste de tous les employés.
SELECT first_name, last_name, position
FROM Employees;

-- 6. Mise à jour du poste d'un employé.
UPDATE Employees
SET position = 'Senior Software Engineer'
WHERE employee_id = 1;

-- 7. Suppression d'un employé.
DELETE FROM Employees
WHERE employee_id = 9;

-- 8. Nom, département et bureau de chaque employé.
SELECT CONCAT(e.first_name, ' ', e.last_name) AS full_name,
       d.department_name,
       d.location AS office
FROM Employees e
JOIN Departments d ON d.department_id = e.department_id;

-- 9. Filtres : membres de l'équipe IT, puis le management, puis les ressources humaines.

-- Membres de l'équipe IT
SELECT e.first_name, e.last_name, e.position
FROM Employees e
JOIN Departments d ON d.department_id = e.department_id
WHERE d.department_name = 'IT';

-- Management
SELECT first_name, last_name, position
FROM Employees
WHERE position LIKE '%Manager%';

-- Ressources humaines
SELECT e.first_name, e.last_name, e.position
FROM Employees e
JOIN Departments d ON d.department_id = e.department_id
WHERE d.department_name = 'Human Resources';

-- 10. Départements dans l'ordre alphabétique avec leur manager respectif.
SELECT d.department_name,
       CONCAT(e.first_name, ' ', e.last_name) AS manager
FROM Departments d
LEFT JOIN Employees e ON e.employee_id = d.department_head
ORDER BY d.department_name ASC;

-- 11. Ajout d'un nouveau département (Marketing) et de ses employés.
INSERT INTO Departments (department_id, department_name, department_head, location)
VALUES (4, 'Marketing', 8, 'Branch Office North');

-- Ajout d'un employé dans le nouveau département.
INSERT INTO Employees (employee_id, first_name, last_name, birthdate, position, department_id)
VALUES (13, 'Lucas', 'Martin', '1994-09-07', 'Marketing Analyst', 4);

-- Mise à jour d'un employé existant vers le nouveau département.
UPDATE Employees
SET department_id = 4
WHERE employee_id = 8;

-- 12. Nouvelle table Projects.
CREATE TABLE Projects (
    project_id   INT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    start_date   DATE,
    end_date     DATE,
    department_id INT,
    FOREIGN KEY (department_id) REFERENCES Departments(department_id)
);

-- Observations (projets) ajoutées à la table.
INSERT INTO Projects (project_id, project_name, start_date, end_date, department_id) VALUES
    (1, 'Migration ERP',         '2024-01-15', '2024-06-30', 1),
    (2, 'Refonte intranet',      '2024-02-01', '2024-05-15', 1),
    (3, 'Campagne de lancement', '2024-03-01', '2024-04-30', 4),
    (4, 'Etude de marché',       '2024-04-01', '2024-07-31', 4);

-- Analyse de la productivité des départements IT et Marketing
-- (nombre de projets et durée moyenne en jours).
SELECT d.department_name,
       COUNT(p.project_id) AS nombre_projets,
       ROUND(AVG(DATEDIFF(p.end_date, p.start_date)), 0) AS duree_moyenne_jours
FROM Departments d
LEFT JOIN Projects p ON p.department_id = d.department_id
WHERE d.department_name IN ('IT', 'Marketing')
GROUP BY d.department_name
ORDER BY d.department_name;
