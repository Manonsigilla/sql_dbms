"""Application Flask du Big Job : calculateur d'empreinte carbone.

Lancement :
    python etl.py      # (optionnel) reconstruit carbonfootprint.db
    python app.py      # http://127.0.0.1:5000
"""
from __future__ import annotations

import math
import sqlite3

from flask import Flask, abort, render_template, request, url_for

from etl import DB_PATH, ensure_database

# Facteurs d'émission médians du GIEC (2014), en gCO2/kWh.
SOURCES = [
    {"key": "coal",      "label": "Charbon",                 "median": 820.0, "color": "#2b2b2b"},
    {"key": "gas",       "label": "Gaz naturel",             "median": 490.0, "color": "#c98b3c"},
    {"key": "oil",       "label": "Pétrole",                 "median": 740.0, "color": "#8a5a83"},
    {"key": "hydro",     "label": "Hydraulique",             "median": 24.0,  "color": "#32738d"},
    {"key": "renewable", "label": "Renouvelable (solaire)",  "median": 41.0,  "color": "#7fa650"},
    {"key": "nuclear",   "label": "Nucléaire",               "median": 12.0,  "color": "#5c8f8b"},
]

MEDIANS = {source["key"]: source["median"] for source in SOURCES}
HOURS_PER_YEAR = 24 * 365
KG_CO2_PER_TREE_PER_YEAR = 25.0

ensure_database()

app = Flask(__name__)


# ---------------------------------------------------------------------------
# Base de données
# ---------------------------------------------------------------------------

def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def mix_breakdown(row: sqlite3.Row) -> tuple[list[dict], float]:
    """Calcule la contribution de chaque source et l'intensité totale."""
    items = []
    total = 0.0
    for source in SOURCES:
        percentage = float(row[source["key"]])
        contribution = percentage / 100.0 * source["median"]
        total += contribution
        items.append(
            {
                **source,
                "pct": percentage,
                "contribution": contribution,
            }
        )

    for item in items:
        item["emission_share"] = (
            item["contribution"] / total * 100.0 if total > 0 else 0.0
        )
    return items, total


def list_entities(connection: sqlite3.Connection) -> tuple[list[dict], list[dict]]:
    """Liste des pays et des régions, pour la selection box."""
    countries = [
        {"kind": "country", "name": row["country_name"], "label": row["country_name"]}
        for row in connection.execute(
            "SELECT country_name FROM Country ORDER BY country_name"
        )
    ]
    regions = []
    for row in connection.execute(
        "SELECT region_name FROM World ORDER BY region_name"
    ):
        name = row["region_name"]
        regions.append(
            {
                "kind": "world",
                "name": name,
                "label": "Monde (moyenne globale)" if name == "World" else name,
            }
        )
    return countries, regions


def fetch_entity(connection: sqlite3.Connection, kind: str, name: str):
    if kind == "country":
        return connection.execute(
            "SELECT * FROM Country WHERE country_name = ?", (name,)
        ).fetchone()
    if kind == "world":
        return connection.execute(
            "SELECT * FROM World WHERE region_name = ?", (name,)
        ).fetchone()
    return None


def intensity_expression(prefix: str = "") -> str:
    columns = " + ".join(
        f"{prefix}{key} * {median:g}" for key, median in MEDIANS.items()
    )
    return f"({columns}) / 100.0"


def build_observations(connection: sqlite3.Connection) -> dict:
    """Quelques constats calculés en SQL, affichés sur la page d'accueil."""
    expression = intensity_expression()

    world_row = connection.execute(
        "SELECT * FROM World WHERE region_name = 'World'"
    ).fetchone()
    world_items, world_total = mix_breakdown(world_row) if world_row else ([], 0.0)
    coal = next((item for item in world_items if item["key"] == "coal"), None)
    coal_share = coal["emission_share"] if coal else 0.0

    ranked = connection.execute(
        f"SELECT country_name, {expression} AS intensity "
        "FROM Country ORDER BY intensity DESC"
    ).fetchall()
    hottest = dict(ranked[0])
    cleanest = dict(ranked[-1])
    ratio = hottest["intensity"] / cleanest["intensity"] if cleanest["intensity"] else 0.0

    regions = connection.execute(
        f"SELECT region_name, {expression} AS intensity "
        "FROM World WHERE region_name <> 'World' ORDER BY intensity DESC"
    ).fetchall()
    top_region = dict(regions[0])
    bottom_region = dict(regions[-1])

    low_carbon = connection.execute(
        "SELECT country_name, ROUND(hydro + renewable + nuclear, 1) AS part "
        "FROM Country WHERE hydro + renewable + nuclear >= 90 "
        "ORDER BY part DESC"
    ).fetchall()

    coal_heavy_count = connection.execute(
        "SELECT COUNT(*) FROM Country WHERE coal > 50"
    ).fetchone()[0]
    country_count = connection.execute(
        "SELECT COUNT(*) FROM Country"
    ).fetchone()[0]

    return {
        "country_count": country_count,
        "coal_share": coal_share,
        "coal_heavy_count": coal_heavy_count,
        "hottest": hottest,
        "cleanest": cleanest,
        "ratio": ratio,
        "top_region": top_region,
        "bottom_region": bottom_region,
        "low_carbon_count": len(low_carbon),
        "low_carbon_names": [row["country_name"] for row in low_carbon[:3]],
    }


# ---------------------------------------------------------------------------
# Filtres de template
# ---------------------------------------------------------------------------

@app.template_filter("fr")
def fr_number(value, decimals: int = 1) -> str:
    """Formate un nombre à la française : 1 234,5."""
    if value is None:
        return "—"
    formatted = f"{float(value):,.{decimals}f}"
    return formatted.replace(",", " ").replace(".", ",")


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    connection = get_connection()
    try:
        countries, regions = list_entities(connection)
        preview_countries = connection.execute(
            "SELECT * FROM Country ORDER BY country_name LIMIT 10"
        ).fetchall()
        preview_regions = connection.execute(
            "SELECT * FROM World ORDER BY region_name"
        ).fetchall()
        world_row = connection.execute(
            "SELECT * FROM World WHERE region_name = 'World'"
        ).fetchone()
        world_items, world_total = mix_breakdown(world_row) if world_row else ([], 0.0)
        observations = build_observations(connection)
    finally:
        connection.close()

    return render_template(
        "index.html",
        sources=SOURCES,
        countries=countries,
        regions=regions,
        selected="country|Albania",
        preview_countries=preview_countries,
        preview_regions=preview_regions,
        world_items=world_items,
        world_total=world_total,
        observations=observations,
    )


@app.route("/resultat")
def result():
    entity = request.args.get("entity", "country|Albania")
    kind, separator, name = entity.partition("|")
    if not separator or kind not in {"country", "world"} or not name:
        abort(400)

    connection = get_connection()
    try:
        row = fetch_entity(connection, kind, name)
        if row is None:
            abort(404)
        countries, regions = list_entities(connection)
        items, total = mix_breakdown(row)
    finally:
        connection.close()

    display_name = "Monde (moyenne globale)" if kind == "world" and name == "World" else name

    raw_power = request.args.get("puissance", "1").strip().replace(",", ".")
    power_error = False
    try:
        power = float(raw_power) if raw_power else 1.0
        if power < 0:
            raise ValueError
    except ValueError:
        power = 1.0
        power_error = True

    total_kg = total / 1000.0
    annual_kg = total_kg * HOURS_PER_YEAR * power
    trees = math.ceil(annual_kg / KG_CO2_PER_TREE_PER_YEAR) if annual_kg > 0 else 0

    return render_template(
        "result.html",
        kinds_label="Région du monde" if kind == "world" else "Pays",
        kind=kind,
        entity=f"{kind}|{name}",
        display_name=display_name,
        countries=countries,
        regions=regions,
        items=items,
        total=total,
        total_kg=total_kg,
        power=power,
        power_display=f"{power:g}",
        power_error=power_error,
        annual_kg=annual_kg,
        trees=trees,
        hours_per_year=HOURS_PER_YEAR,
        kg_per_tree=KG_CO2_PER_TREE_PER_YEAR,
    )


if __name__ == "__main__":
    app.run(debug=True)
