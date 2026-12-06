-- Big Job — Question 2
-- Création de la base CarbonFootprint et des tables Country / World (MySQL).
--
-- L'application Flask fournie tourne avec SQLite : etl.py crée automatiquement
-- les mêmes tables dans carbonfootprint.db. Ce script est l'équivalent MySQL,
-- utile si l'on souhaite héberger les données sur un serveur MySQL.

CREATE DATABASE IF NOT EXISTS CarbonFootprint
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE CarbonFootprint;

CREATE TABLE Country (
    country_id   INT AUTO_INCREMENT PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL UNIQUE,
    coal         DECIMAL(5,1) NOT NULL DEFAULT 0,
    gas          DECIMAL(5,1) NOT NULL DEFAULT 0,
    oil          DECIMAL(5,1) NOT NULL DEFAULT 0,
    hydro        DECIMAL(5,1) NOT NULL DEFAULT 0,
    renewable    DECIMAL(5,1) NOT NULL DEFAULT 0,
    nuclear      DECIMAL(5,1) NOT NULL DEFAULT 0
);

CREATE TABLE World (
    world_id    INT AUTO_INCREMENT PRIMARY KEY,
    region_name VARCHAR(100) NOT NULL UNIQUE,
    coal        DECIMAL(5,1) NOT NULL DEFAULT 0,
    gas         DECIMAL(5,1) NOT NULL DEFAULT 0,
    oil         DECIMAL(5,1) NOT NULL DEFAULT 0,
    hydro       DECIMAL(5,1) NOT NULL DEFAULT 0,
    renewable   DECIMAL(5,1) NOT NULL DEFAULT 0,
    nuclear     DECIMAL(5,1) NOT NULL DEFAULT 0
);

-- Après l'import du CSV (colonnes : Country;Coal;Gas;Oil;Hydro;Renewable;Nuclear),
-- les lignes situées avant la ligne vide vont dans Country, celles d'après dans
-- World. Exemple avec LOAD DATA LOCAL INFILE (adapter le chemin) :
--
-- LOAD DATA LOCAL INFILE '../data/carbon-footprint-data.csv'
-- INTO TABLE Country
-- FIELDS TERMINATED BY ';'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 LINES
-- (country_name, coal, gas, oil, hydro, renewable, nuclear);
