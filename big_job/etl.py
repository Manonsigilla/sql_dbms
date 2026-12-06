"""ETL du Big Job : construit la base SQLite ``carbonfootprint.db``.

Le CSV source (../data/carbon-footprint-data.csv) est encodé en cp1252 et
utilise le point-virgule comme séparateur. Il contient d'abord les pays, puis
une ligne vide, puis les agrégats régionaux. On alimente donc deux tables :
``Country`` et ``World``.

Usage :
    python etl.py
"""
from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR.parent / "data" / "carbon-footprint-data.csv"
DB_PATH = BASE_DIR / "carbonfootprint.db"

# Ordre attendu des colonnes de données dans le CSV.
SOURCES = ("coal", "gas", "oil", "hydro", "renewable", "nuclear")

SCHEMA = """
DROP TABLE IF EXISTS Country;
DROP TABLE IF EXISTS World;

CREATE TABLE Country (
    country_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    country_name TEXT NOT NULL UNIQUE,
    coal         REAL NOT NULL DEFAULT 0,
    gas          REAL NOT NULL DEFAULT 0,
    oil          REAL NOT NULL DEFAULT 0,
    hydro        REAL NOT NULL DEFAULT 0,
    renewable    REAL NOT NULL DEFAULT 0,
    nuclear      REAL NOT NULL DEFAULT 0
);

CREATE TABLE World (
    world_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    region_name TEXT NOT NULL UNIQUE,
    coal        REAL NOT NULL DEFAULT 0,
    gas         REAL NOT NULL DEFAULT 0,
    oil         REAL NOT NULL DEFAULT 0,
    hydro       REAL NOT NULL DEFAULT 0,
    renewable   REAL NOT NULL DEFAULT 0,
    nuclear     REAL NOT NULL DEFAULT 0
);
"""


def clean_name(value: str) -> str:
    """Supprime les tirets conditionnels (cp1252) et les espaces superflus."""
    return value.replace("\xad", "-").replace("­", "-").strip()


def to_float(value: str) -> float:
    """Convertit ``12,5`` ou ``12.5`` en float ; une cellule vide vaut 0."""
    value = (value or "").strip().replace(",", ".")
    if not value:
        return 0.0
    try:
        return float(value)
    except ValueError as exc:
        raise ValueError(f"Valeur numérique invalide : {value!r}") from exc


def read_dataset(path: Path = CSV_PATH):
    """Retourne (pays, régions) sous forme de listes de (nom, valeurs)."""
    countries: list[tuple[str, list[float]]] = []
    regions: list[tuple[str, list[float]]] = []
    target = countries

    with path.open(encoding="cp1252", newline="") as handle:
        reader = csv.reader(handle, delimiter=";")
        header = next(reader, None)
        if not header or header[0].strip().lower() != "country":
            raise ValueError(f"En-tête inattendu dans {path}: {header!r}")

        for row in reader:
            if not row or all(not cell.strip() for cell in row):
                # Ligne vide : on passe des pays aux agrégats régionaux.
                target = regions
                continue
            if len(row) < 1 + len(SOURCES):
                continue
            name = clean_name(row[0])
            values = [to_float(cell) for cell in row[1 : 1 + len(SOURCES)]]
            target.append((name, values))

    if not countries or not regions:
        raise ValueError("Le CSV ne contient pas les sections pays et régions attendues.")
    return countries, regions


def build_database(rebuild: bool = True) -> tuple[int, int]:
    """Crée la base SQLite et insère les données. Retourne (nb pays, nb régions)."""
    countries, regions = read_dataset()

    if rebuild and DB_PATH.exists():
        DB_PATH.unlink()

    connection = sqlite3.connect(DB_PATH)
    try:
        connection.executescript(SCHEMA)
        connection.executemany(
            f"INSERT INTO Country (country_name, {', '.join(SOURCES)}) "
            f"VALUES (?, {', '.join('?' for _ in SOURCES)})",
            [(name, *values) for name, values in countries],
        )
        connection.executemany(
            f"INSERT INTO World (region_name, {', '.join(SOURCES)}) "
            f"VALUES (?, {', '.join('?' for _ in SOURCES)})",
            [(name, *values) for name, values in regions],
        )
        connection.commit()
    finally:
        connection.close()

    return len(countries), len(regions)


def ensure_database() -> None:
    """Construit la base si elle manque ou si le CSV est plus récent."""
    if (
        not DB_PATH.exists()
        or CSV_PATH.stat().st_mtime > DB_PATH.stat().st_mtime
    ):
        build_database()


if __name__ == "__main__":
    nb_countries, nb_regions = build_database()
    print(f"Base créée : {DB_PATH}")
    print(f"  Country : {nb_countries} lignes")
    print(f"  World   : {nb_regions} lignes")
