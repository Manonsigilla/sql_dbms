# -*- coding: utf-8 -*-
"""Génère la présentation PowerPoint du Big Job.

Palette et typographie reprennent celles de l'application Flask :
papier sauge, encre forêt, accent ambre, chiffres en monospace.

Usage :
    python make_slides.py
"""
from __future__ import annotations

import os

from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from notes_content import MEMO, NOTES

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE_DIR, "assets")
OUTPUT = os.path.join(BASE_DIR, "Presentation_Big_Job.pptx")

# --- Design tokens (identiques à static/style.css) -------------------------
INK = RGBColor.from_string("15231D")
INK_SOFT = RGBColor.from_string("45534B")
PAPER = RGBColor.from_string("ECEFE7")
PAPER2 = RGBColor.from_string("E0E5DA")
CHALK = RGBColor.from_string("F8F9F4")
PINE = RGBColor.from_string("1E3A30")
PINE_LIGHT = RGBColor.from_string("24463A")
PINE_LINE = RGBColor.from_string("3B5B4D")
AMBER = RGBColor.from_string("D99A3A")
AMBER_SOFT = RGBColor.from_string("F0D9AD")
LINE = RGBColor.from_string("C9D0C5")
MIST = RGBColor.from_string("CFD9D1")
MIST_DIM = RGBColor.from_string("93A79C")

DISPLAY = "Georgia"
BODY = "Segoe UI"
MONO = "Consolas"

SOURCES = [
    ("Charbon", "2B2B2B", 820, 40.7, 69.9),
    ("Gaz naturel", "C98B3C", 490, 21.6, 22.2),
    ("Pétrole", "8A5A83", 740, 4.1, 6.4),
    ("Hydraulique", "32738D", 24, 16.2, 0.8),
    ("Renouvelable", "7FA650", 41, 6.0, 0.5),
    ("Nucléaire", "5C8F8B", 12, 10.6, 0.3),
]
SOURCE_HEX = [s[1] for s in SOURCES]
MIX_SHARES = [s[3] for s in SOURCES]
EMISSION_SHARES = [s[4] for s in SOURCES]

REGIONS = [
    ("Latin America & Caribbean", 273.2),
    ("Europe & Central", 337.3),
    ("North America", 428.8),
    ("Sub-Saharan Africa", 501.6),
    ("Middle East & North Afrika", 555.9),
    ("East Asia & Pacific", 585.1),
    ("South Asia", 626.8),
]

TOTAL_SLIDES = 12


# --- Helpers ---------------------------------------------------------------
def C(hex_value: str) -> RGBColor:
    return RGBColor.from_string(hex_value)


def rect(slide, x, y, w, h, fill=None, line=None, lw=0.75,
         shape=MSO_SHAPE.RECTANGLE):
    obj = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    obj.shadow.inherit = False
    if fill is None:
        obj.fill.background()
    else:
        obj.fill.solid()
        obj.fill.fore_color.rgb = fill
    if line is None:
        obj.line.fill.background()
    else:
        obj.line.color.rgb = line
        obj.line.width = Pt(lw)
    return obj


def rich(slide, x, y, w, h, paragraphs, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, para in enumerate(paragraphs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = para.get("align", PP_ALIGN.LEFT)
        if "space_after" in para:
            p.space_after = Pt(para["space_after"])
        if "space_before" in para:
            p.space_before = Pt(para["space_before"])
        if "line_spacing" in para:
            p.line_spacing = para["line_spacing"]
        for run in para.get("runs", []):
            r = p.add_run()
            r.text = run["text"]
            f = r.font
            f.name = run.get("font", BODY)
            f.size = Pt(run.get("size", 14))
            f.bold = run.get("bold", False)
            f.italic = run.get("italic", False)
            f.color.rgb = run.get("color", INK)
            if run.get("spc"):
                r._r.get_or_add_rPr().set("spc", str(int(run["spc"])))
    return box


def one_run(slide, x, y, w, h, text, font=BODY, size=14, color=INK, bold=False,
            italic=False, align=PP_ALIGN.LEFT, spc=None, anchor=MSO_ANCHOR.TOP,
            line_spacing=None):
    para = {"runs": [{"text": text, "font": font, "size": size, "color": color,
                      "bold": bold, "italic": italic, "spc": spc}],
            "align": align}
    if line_spacing:
        para["line_spacing"] = line_spacing
    return rich(slide, x, y, w, h, [para], anchor=anchor)


def slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def new_slide(prs, bg=PAPER):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide_bg(slide, bg)
    return slide


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def eyebrow(slide, text, x=0.75, y=0.52, color=PINE):
    rect(slide, x, y + 0.105, 0.26, 0.014, fill=AMBER)
    one_run(slide, x + 0.38, y, 8.0, 0.26, text, font=MONO, size=8.5,
            color=color, bold=True, spc=150)


def page_header(slide, eyebrow_text, title_text, dark=False):
    eyebrow(slide, eyebrow_text, color=AMBER if dark else PINE)
    one_run(slide, 0.75, 0.84, 11.8, 0.78, title_text, font=DISPLAY, size=29,
            color=CHALK if dark else INK, line_spacing=1.0)
    rect(slide, 0.75, 1.62, 11.83, 0.01,
         fill=PINE_LINE if dark else LINE)


def footer(slide, number, dark=False):
    rect(slide, 0.75, 7.02, 11.83, 0.01, fill=PINE_LINE if dark else LINE)
    rect(slide, 0.75, 7.18, 0.075, 0.075, fill=AMBER).rotation = 45
    one_run(slide, 0.9, 7.13, 4.0, 0.22, "CARBONE / kWh  ·  HELLO DBMS",
            font=MONO, size=7.5, color=MIST_DIM if dark else INK_SOFT, spc=100)
    one_run(slide, 10.5, 7.13, 2.08, 0.22, f"{number:02d} / {TOTAL_SLIDES:02d}",
            font=MONO, size=7.5, color=MIST_DIM if dark else INK_SOFT,
            align=PP_ALIGN.RIGHT)


def ribbon(slide, x, y, w, h, shares, colors):
    total = float(sum(shares))
    cursor = x
    for share, color in zip(shares, colors):
        seg_w = w * share / total
        rect(slide, cursor, y, seg_w, h, fill=C(color))
        cursor += seg_w


def source_legend(slide, x, y, w, text_color=INK_SOFT, size=8.0):
    cell = w / len(SOURCES)
    for i, (name, hex_value, *_rest) in enumerate(SOURCES):
        cx = x + i * cell
        rect(slide, cx, y + 0.055, 0.085, 0.085, fill=C(hex_value))
        one_run(slide, cx + 0.14, y, cell - 0.16, 0.2, name, font=BODY,
                size=size, color=text_color)


def stat_card(slide, x, y, w, h, figure, label, sub):
    rect(slide, x, y, w, h, fill=CHALK, line=LINE)
    rect(slide, x, y, 0.055, h, fill=AMBER)
    rich(slide, x + 0.2, y + 0.13, w - 0.34, h - 0.22, [
        {"runs": [{"text": figure, "font": MONO, "size": 23, "color": INK,
                   "bold": True}], "space_after": 1},
        {"runs": [{"text": label.upper(), "font": MONO, "size": 7.2,
                   "color": PINE, "spc": 80}], "space_after": 1},
        {"runs": [{"text": sub, "font": BODY, "size": 7.6,
                   "color": INK_SOFT}]},
    ])


def picture(slide, path, x, y, w):
    image = Image.open(path)
    iw, ih = image.size
    h = w * ih / iw
    pic = slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    pic.line.color.rgb = LINE
    pic.line.width = Pt(1)
    return h


def draw_table(slide, x, y, w, headers, rows, fractions, row_h=0.4,
               header_h=0.4, font_size=9.5, header_size=8.0, aligns=None,
               swatches=None):
    widths = [w * f for f in fractions]
    rect(slide, x, y, w, header_h, fill=PINE)
    cx = x
    for i, head in enumerate(headers):
        al = aligns[i] if aligns else PP_ALIGN.LEFT
        one_run(slide, cx + 0.12, y, widths[i] - 0.2, header_h,
                head.upper(), font=MONO, size=header_size, color=CHALK,
                spc=60, align=al, anchor=MSO_ANCHOR.MIDDLE)
        cx += widths[i]
    cy = y + header_h
    for r, row in enumerate(rows):
        rect(slide, x, cy, w, row_h, fill=CHALK if r % 2 == 0 else PAPER2)
        rect(slide, x, cy + row_h - 0.008, w, 0.008, fill=LINE)
        cx = x
        for i, cell in enumerate(row):
            al = aligns[i] if aligns else PP_ALIGN.LEFT
            tx = cx + 0.12
            tw = widths[i] - 0.2
            if i == 0 and swatches:
                rect(slide, cx + 0.12, cy + row_h / 2 - 0.055, 0.11, 0.11,
                     fill=C(swatches[r]))
                tx = cx + 0.31
                tw = widths[i] - 0.39
            one_run(slide, tx, cy, tw, row_h, str(cell),
                    font=BODY if i == 0 else MONO, size=font_size,
                    color=INK if i == 0 else INK_SOFT, align=al,
                    anchor=MSO_ANCHOR.MIDDLE)
            cx += widths[i]
        cy += row_h


def region_chart(slide, x, y, w, h):
    data = CategoryChartData()
    data.categories = [name for name, _ in REGIONS]
    data.add_series("Intensité", [value for _, value in REGIONS])
    frame = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x),
                                   Inches(y), Inches(w), Inches(h), data)
    chart = frame.chart
    chart.has_title = False
    chart.has_legend = False
    chart.font.name = BODY
    chart.font.size = Pt(8)
    chart.font.color.rgb = INK_SOFT

    plot = chart.plots[0]
    plot.gap_width = 45
    plot.has_data_labels = True
    labels = plot.data_labels
    labels.show_value = True
    labels.number_format = "0.0"
    labels.number_format_is_linked = False
    labels.font.name = MONO
    labels.font.size = Pt(8)
    labels.font.color.rgb = CHALK
    labels.position = XL_LABEL_POSITION.INSIDE_END

    series = plot.series[0]
    series.format.fill.solid()
    series.format.fill.fore_color.rgb = PINE

    chart.category_axis.tick_labels.font.size = Pt(8)
    chart.category_axis.format.line.color.rgb = LINE
    value_axis = chart.value_axis
    value_axis.minimum_scale = 0
    value_axis.maximum_scale = 700
    value_axis.major_unit = 100
    value_axis.tick_labels.font.size = Pt(7.5)
    value_axis.format.line.fill.background()
    value_axis.has_major_gridlines = True
    value_axis.major_gridlines.format.line.color.rgb = RGBColor(0xDD, 0xE3, 0xD9)
    value_axis.major_gridlines.format.line.width = Pt(0.5)


# --- Construction ----------------------------------------------------------
def build():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 1 — Titre -------------------------------------------------------------
    s = new_slide(prs, PINE)
    rect(s, 0.75, 0.55, 0.1, 0.1, fill=AMBER).rotation = 45
    one_run(s, 0.95, 0.48, 3.6, 0.28, "CARBONE / kWh", font=MONO, size=10,
            color=CHALK, bold=True, spc=220)
    one_run(s, 9.0, 0.49, 3.58, 0.26, "HELLO DBMS · PRÉSENTATION FINALE",
            font=MONO, size=7.5, color=MIST_DIM, align=PP_ALIGN.RIGHT, spc=100)

    eyebrow(s, "HELLO DBMS · BIG JOB", x=0.75, y=1.45, color=AMBER)
    rich(s, 0.75, 1.82, 7.9, 2.5, [
        {"runs": [{"text": "L'électricité n'a pas", "font": DISPLAY, "size": 43,
                   "color": CHALK}], "line_spacing": 0.98, "space_after": 0},
        {"runs": [{"text": "le même poids ", "font": DISPLAY, "size": 43,
                   "color": CHALK},
                  {"text": "partout.", "font": DISPLAY, "size": 43,
                   "color": AMBER, "italic": True}],
         "line_spacing": 0.98},
    ])
    one_run(s, 0.75, 4.32, 7.5, 1.0,
            "Calculateur d'empreinte carbone de la production d'électricité — "
            "des requêtes SQL à l'application Flask.",
            font=BODY, size=15.5, color=MIST, line_spacing=1.25)
    one_run(s, 0.75, 5.67, 7.4, 0.3,
            "Jobs 1–9 · Analyse exploratoire · Résultats",
            font=MONO, size=8, color=MIST_DIM, spc=50)

    # Carte instrument
    rect(s, 9.0, 1.5, 3.55, 3.25, fill=PINE_LIGHT, line=PINE_LINE)
    rect(s, 9.0, 1.5, 3.55, 0.05, fill=AMBER)
    one_run(s, 9.25, 1.72, 3.05, 0.24, "INTENSITÉ MONDIALE · 2015",
            font=MONO, size=7.2, color=MIST_DIM, spc=100)
    one_run(s, 9.25, 1.98, 3.05, 0.75, "477,5", font=MONO, size=38,
            color=AMBER, bold=True)
    one_run(s, 9.25, 2.72, 3.05, 0.24, "g CO₂ / kWh", font=MONO, size=9,
            color=MIST)
    ribbon(s, 9.25, 3.12, 3.05, 0.14, EMISSION_SHARES, SOURCE_HEX)
    one_run(s, 9.25, 3.42, 3.05, 0.6,
            "Mix mondial 2015 · 141 pays + 8 régions", font=BODY, size=8,
            color=MIST_DIM, line_spacing=1.3)

    one_run(s, 0.75, 6.23, 11.8, 0.2,
            "CONTRIBUTION DE CHAQUE SOURCE AUX ÉMISSIONS MONDIALES · GIEC 2014",
            font=MONO, size=7, color=MIST_DIM, spc=60)
    ribbon(s, 0.75, 6.48, 11.83, 0.16, EMISSION_SHARES, SOURCE_HEX)
    footer(s, 1, dark=True)
    notes(s, NOTES[1])

    # 2 — Sommaire ----------------------------------------------------------
    s = new_slide(prs)
    page_header(s, "SOMMAIRE", "Cinq mouvements")
    agenda = [
        ("1", "Jobs 1–9", "Le socle SQL : sélection, jointures, agrégats, DDL/DML."),
        ("2", "Big Job : contexte", "Empreinte carbone de l'électricité, dataset 2015."),
        ("3", "Stack & construction", "CSV → ETL → SQLite → Flask → HTML/CSS."),
        ("4", "Analyse exploratoire", "Dix requêtes, mix mondial, régions, pays."),
        ("5", "Application & résultats", "Parcours, calcul Albanie, design system."),
    ]
    y = 1.95
    for num, title, detail in agenda:
        one_run(s, 0.75, y + 0.06, 0.5, 0.35, num, font=MONO, size=13,
                color=AMBER, bold=True)
        one_run(s, 1.3, y, 4.1, 0.4, title, font=DISPLAY, size=18, color=INK)
        one_run(s, 5.55, y + 0.06, 5.5, 0.4, detail, font=BODY, size=10.5,
                color=INK_SOFT)
        rect(s, 0.75, y + 0.72, 11.83, 0.008, fill=LINE)
        y += 0.77
    one_run(s, 0.75, 6.15, 11.8, 0.5,
            "Fil rouge : partir des requêtes SQL et arriver à un outil qui "
            "calcule, explique et met en perspective.",
            font=DISPLAY, size=13, color=PINE, italic=True)
    footer(s, 2)
    notes(s, NOTES[2])

    # 3 — Jobs 1–9 ----------------------------------------------------------
    s = new_slide(prs)
    page_header(s, "HELLO SQL", "Neuf jobs, une progression")
    jobs = [
        ("1", "Sélection & filtres", "SELECT, WHERE, comparaisons · world"),
        ("2", "Motifs de texte", "LIKE, jokers % et _ · world"),
        ("3", "Tri & conditions", "ORDER BY, WHERE age > 20 · students"),
        ("4", "Filtres avancés", "BETWEEN, critères combinés · nobel"),
        ("5", "Sous-requêtes", "Se comparer aux agrégats de Russie, Italie, Allemagne"),
        ("6", "Agrégations", "SUM, GROUP BY, HAVING · population, régions, PIB"),
        ("7", "Jointures", "JOIN game / goal / eteam · UEFA EURO 2012"),
        ("8", "DDL & DML", "CREATE, INSERT, UPDATE, DELETE · SomeCompany"),
        ("9", "Analyse exploratoire", "6+ variables de world : literacy, migration, climat…"),
    ]
    card_w = 3.823
    for i, (num, title, detail) in enumerate(jobs):
        col, row = i % 3, i // 3
        x = 0.75 + col * (card_w + 0.18)
        y = 1.82 + row * 1.53
        rect(s, x, y, card_w, 1.38, fill=CHALK, line=LINE)
        rect(s, x, y, card_w, 0.045, fill=AMBER)
        one_run(s, x + 0.16, y + 0.13, 0.4, 0.25, num, font=MONO, size=11,
                color=AMBER, bold=True)
        one_run(s, x + 0.55, y + 0.11, card_w - 0.7, 0.3, title, font=BODY,
                size=12, color=INK, bold=True)
        one_run(s, x + 0.16, y + 0.5, card_w - 0.32, 0.8, detail, font=BODY,
                size=9.2, color=INK_SOFT, line_spacing=1.2)
        rect(s, x + 0.16, y + 1.08, card_w - 0.32, 0.008, fill=LINE)
        one_run(s, x + 0.16, y + 1.13, card_w - 0.32, 0.2,
                f"Jobs/job{i + 1}.sql", font=MONO, size=6.8, color=INK_SOFT,
                align=PP_ALIGN.RIGHT)
    one_run(s, 0.75, 6.42, 11.8, 0.25,
            "Chaque job est un fichier autonome : Jobs/job1.sql … Jobs/job9.sql",
            font=MONO, size=8, color=INK_SOFT, spc=40)
    footer(s, 3)
    notes(s, NOTES[3])

    # 4 — Big Job contexte --------------------------------------------------
    s = new_slide(prs)
    page_header(s, "BIG JOB", "Comprendre l'empreinte de l'électricité")
    rich(s, 0.75, 1.9, 6.95, 2.6, [
        {"runs": [{"text": "L'empreinte carbone mesure les émissions de gaz à "
                           "effet de serre imputables à une activité humaine.",
                   "font": BODY, "size": 14.5, "color": INK}],
         "space_after": 10, "line_spacing": 1.2},
        {"runs": [{"text": "Ici : la production d'électricité en 2015. Un kWh "
                           "ne pèse pas pareil selon qu'il vient du charbon, du "
                           "gaz, de l'hydraulique ou du nucléaire.",
                   "font": BODY, "size": 12.5, "color": INK_SOFT}],
         "space_after": 10, "line_spacing": 1.25},
        {"runs": [{"text": "Objectif : rendre ce poids visible, puis le "
                           "traduire en émissions annuelles et en arbres à "
                           "planter.",
                   "font": BODY, "size": 12.5, "color": INK_SOFT}],
         "line_spacing": 1.25},
    ])
    rect(s, 0.75, 4.62, 6.95, 1.35, fill=CHALK, line=LINE)
    rect(s, 0.75, 4.62, 0.055, 1.35, fill=AMBER)
    rich(s, 1.0, 4.82, 6.5, 1.0, [
        {"runs": [{"text": "« Combien de grammes de CO₂ pour 1 kWh ? "
                           "Combien d'arbres pour l'absorber ? »",
                   "font": DISPLAY, "size": 15.5, "color": PINE,
                   "italic": True}], "line_spacing": 1.2},
    ])
    one_run(s, 0.75, 6.18, 6.95, 0.3,
            "Contribution = % d'utilisation × médiane gCO₂/kWh",
            font=MONO, size=9, color=INK_SOFT)

    rect(s, 8.05, 1.8, 4.53, 4.35, fill=PINE)
    rect(s, 8.05, 1.8, 4.53, 0.05, fill=AMBER)
    one_run(s, 8.3, 2.02, 4.0, 0.25, "LE DATASET", font=MONO, size=7.5,
            color=AMBER, spc=120)
    for fig, label, fx, fy in [
        ("141", "PAYS", 8.3, 2.45),
        ("8", "RÉGIONS DU MONDE", 10.4, 2.45),
        ("6", "SOURCES D'ÉNERGIE", 8.3, 3.5),
        ("2015", "ANNÉE DE RÉFÉRENCE", 10.4, 3.5),
    ]:
        one_run(s, fx, fy, 1.95, 0.55, fig, font=MONO, size=26, color=AMBER,
                bold=True)
        one_run(s, fx, fy + 0.52, 1.95, 0.3, label, font=MONO, size=7,
                color=MIST_DIM, spc=60)
    rect(s, 8.3, 4.55, 4.03, 0.008, fill=PINE_LINE)
    one_run(s, 8.3, 4.72, 4.03, 0.8,
            "Deux tables : Country et World. Chaque ligne donne le % "
            "d'utilisation des six sources.",
            font=BODY, size=8.5, color=MIST, line_spacing=1.3)
    one_run(s, 8.3, 5.65, 4.03, 0.25, "Source : données 2015 · médianes GIEC 2014",
            font=MONO, size=6.8, color=MIST_DIM)
    footer(s, 4)
    notes(s, NOTES[4])

    # 5 — Stack & architecture ---------------------------------------------
    s = new_slide(prs)
    page_header(s, "STACK TECHNIQUE", "Une chaîne simple et reproductible")
    stack = [
        ("Python 3", "ETL, calculs, validation"),
        ("Flask 3 · Jinja2", "Routes / et /resultat, templates"),
        ("SQLite", "Base embarquée — schéma MySQL fourni"),
        ("HTML · CSS", "Responsive, sans dépendance externe"),
        ("csv · sqlite3", "ETL en bibliothèque standard"),
    ]
    y = 1.88
    for name, detail in stack:
        rect(s, 0.75, y, 4.55, 0.72, fill=CHALK, line=LINE)
        rect(s, 0.75, y, 0.05, 0.72, fill=AMBER)
        one_run(s, 0.98, y + 0.1, 4.1, 0.26, name, font=MONO, size=10.5,
                color=INK, bold=True)
        one_run(s, 0.98, y + 0.37, 4.1, 0.25, detail, font=BODY, size=8.5,
                color=INK_SOFT)
        y += 0.82

    flow = [
        ("01 · SOURCE", "data/carbon-footprint-data.csv"),
        ("02 · ETL", "etl.py — nettoyage, import, idempotent"),
        ("03 · BASE", "carbonfootprint.db — Country & World"),
        ("04 · APPLICATION", "app.py — requêtes, calculs, routes"),
        ("05 · INTERFACE", "templates + static — Jinja, HTML, CSS"),
    ]
    x, w, h = 5.7, 6.88, 0.72
    y = 1.88
    for i, (label, detail) in enumerate(flow):
        rect(s, x, y, w, h, fill=CHALK, line=LINE)
        one_run(s, x + 0.18, y + 0.1, 2.0, 0.22, label, font=MONO, size=7,
                color=AMBER, bold=True, spc=100)
        one_run(s, x + 0.18, y + 0.34, w - 0.36, 0.28, detail, font=BODY,
                size=9.2, color=INK_SOFT)
        if i < len(flow) - 1:
            arrow = rect(s, x + w / 2 - 0.09, y + h + 0.02, 0.18, 0.18,
                         fill=AMBER, shape=MSO_SHAPE.DOWN_ARROW)
            arrow.adjustments[0] = 0.35
        y += h + 0.22
    one_run(s, 5.7, 6.45, 6.88, 0.3,
            "Un seul point d'entrée : python app.py · base reconstruite si le CSV change.",
            font=MONO, size=7.8, color=INK_SOFT)
    footer(s, 5)
    notes(s, NOTES[5])

    # 6 — Construction ------------------------------------------------------
    s = new_slide(prs)
    page_header(s, "CONSTRUCTION", "Du CSV brut à l'interface : six étapes")
    steps = [
        ("1", "Importer", "CSV cp1252, séparateur ;, virgules décimales, ligne vide entre pays et régions."),
        ("2", "Modéliser", "Country et World : six sources, clés primaires, noms uniques."),
        ("3", "Analyser", "Dix requêtes SQL : mix, intensités, parts, classements."),
        ("4", "Calculer", "Contribution = % × médiane ; total, annuel, arbres."),
        ("5", "Exposer", "Routes / et /resultat, paramètres validés, cas 400/404."),
        ("6", "Soigner", "Ruban, sélecteur, tableau, responsive, accessibilité."),
    ]
    card_w = 1.85
    outputs = ["pays + régions", "Country, World", "10 requêtes",
               "gCO₂, kg, arbres", "/ et /resultat", "ruban, responsive"]
    for i, (num, title, detail) in enumerate(steps):
        x = 0.75 + i * 1.97
        rect(s, x, 1.95, card_w, 3.45, fill=CHALK, line=LINE)
        rect(s, x, 1.95, card_w, 0.05, fill=AMBER)
        one_run(s, x + 0.16, 2.12, 0.5, 0.4, num, font=MONO, size=22,
                color=AMBER, bold=True)
        one_run(s, x + 0.16, 2.62, card_w - 0.32, 0.3, title, font=BODY,
                size=11.5, color=INK, bold=True)
        one_run(s, x + 0.16, 2.98, card_w - 0.32, 1.6, detail, font=BODY,
                size=8.4, color=INK_SOFT, line_spacing=1.28)
        rect(s, x + 0.16, 4.72, card_w - 0.32, 0.008, fill=LINE)
        one_run(s, x + 0.16, 4.84, card_w - 0.32, 0.4, "→ " + outputs[i],
                font=MONO, size=7.4, color=PINE, line_spacing=1.2)
    rect(s, 0.75, 5.72, 11.83, 0.7, fill=PAPER2, line=LINE)
    rect(s, 0.75, 5.72, 0.055, 0.7, fill=AMBER)
    rich(s, 1.0, 5.72, 11.3, 0.7, [
        {"runs": [{"text": "VÉRIFIÉ  ", "font": MONO, "size": 7.5,
                   "color": PINE, "bold": True, "spc": 100},
                  {"text": "ETL 141 pays / 8 régions · 10 requêtes SQL · "
                           "cas Albanie 210,24 kg · 9 arbres · desktop & mobile",
                   "font": BODY, "size": 9.5, "color": INK_SOFT}]},
    ], anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 6)
    notes(s, NOTES[6])

    # 7 — Modèle de données -------------------------------------------------
    s = new_slide(prs)
    page_header(s, "MODÈLE DE DONNÉES", "Deux tables, six variables")

    for title, count, fields, y in [
        ("Country", "141 lignes",
         ["country_id      INT  PK",
          "country_name    VARCHAR  UNIQUE",
          "coal … nuclear  DECIMAL(5,1)"], 1.85),
        ("World", "8 lignes",
         ["world_id        INT  PK",
          "region_name     VARCHAR  UNIQUE",
          "coal … nuclear  DECIMAL(5,1)"], 3.72),
    ]:
        rect(s, 0.75, y, 3.65, 1.62, fill=CHALK, line=LINE)
        rect(s, 0.75, y, 0.05, 1.62, fill=AMBER)
        one_run(s, 0.98, y + 0.12, 2.2, 0.3, title, font=DISPLAY, size=15,
                color=INK)
        one_run(s, 2.9, y + 0.17, 1.35, 0.22, count, font=MONO, size=7.5,
                color=INK_SOFT, align=PP_ALIGN.RIGHT)
        rich(s, 0.98, y + 0.55, 3.2, 0.8, [
            {"runs": [{"text": f, "font": MONO, "size": 8.4,
                       "color": INK_SOFT}], "space_after": 2,
             "line_spacing": 1.05} for f in fields
        ])
        rect(s, 0.98, y + 1.12, 3.15, 0.008, fill=LINE)
        one_run(s, 0.98, y + 1.2, 3.2, 0.35,
                "6 sources : coal · gas · oil · hydro · renewable · nuclear",
                font=MONO, size=6.4, color=INK_SOFT, line_spacing=1.15)
    one_run(s, 0.75, 5.55, 3.65, 0.7,
            "etl.py crée ces tables dans carbonfootprint.db.\n"
            "schema.sql : équivalent MySQL.",
            font=MONO, size=7.5, color=INK_SOFT, line_spacing=1.4)

    one_run(s, 4.75, 1.55, 7.8, 0.25,
            "FACTEURS D'ÉMISSION MÉDIANS · GIEC 2014", font=MONO, size=7.5,
            color=PINE, bold=True, spc=80)
    rows = [[name, str(median), f"{mix:.1f} %", f"{em:.1f} %"]
            for name, _hex, median, mix, em in SOURCES]
    draw_table(
        s, 4.75, 1.85, 7.83,
        ["Source", "Médiane gCO₂/kWh", "Part du mix", "Part des émissions"],
        rows, [0.4, 0.22, 0.18, 0.2], row_h=0.4, header_h=0.42,
        font_size=9.2, header_size=7.4,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.RIGHT, PP_ALIGN.RIGHT, PP_ALIGN.RIGHT],
        swatches=[s[1] for s in SOURCES],
    )
    rect(s, 4.75, 5.3, 7.83, 0.9, fill=PAPER2, line=LINE)
    rect(s, 4.75, 5.3, 0.055, 0.9, fill=AMBER)
    one_run(s, 5.0, 5.3, 7.4, 0.9,
            "Contribution = % d'utilisation × médiane. La somme des six "
            "contributions donne l'intensité du pays en gCO₂/kWh.",
            font=BODY, size=9.5, color=INK_SOFT, line_spacing=1.3,
            anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 7)
    notes(s, NOTES[7])

    # 8 — Analyse exploratoire ---------------------------------------------
    s = new_slide(prs)
    page_header(s, "ANALYSE EXPLORATOIRE", "Ce que révèlent les dix requêtes")
    stat_card(s, 0.75, 1.82, 2.85, 1.26, "477,5", "gCO₂/kWh · monde",
              "Intensité moyenne mondiale")
    stat_card(s, 3.74, 1.82, 2.85, 1.26, "69,9 %", "part du charbon",
              "dans les émissions mondiales")
    stat_card(s, 6.73, 1.82, 2.85, 1.26, "×34,8", "écart max / min",
              "Botswana 816,6 · Switzerland 23,5")
    stat_card(s, 9.72, 1.82, 2.85, 1.26, "16", "pays bas carbone",
              "≥ 90 % hydro + renouv. + nucl.")

    rect(s, 0.75, 3.42, 7.55, 3.3, fill=CHALK, line=LINE)
    one_run(s, 0.98, 3.58, 7.1, 0.22,
            "INTENSITÉ PAR RÉGION (gCO₂/kWh) · MONDE = 477,5",
            font=MONO, size=7.2, color=PINE, bold=True, spc=60)
    region_chart(s, 0.0, 3.82, 8.5, 2.75)

    rect(s, 8.58, 3.42, 4.0, 3.3, fill=CHALK, line=LINE)
    rect(s, 8.58, 3.42, 0.05, 3.3, fill=AMBER)
    one_run(s, 8.82, 3.6, 3.5, 0.3, "Trois constats", font=DISPLAY, size=14,
            color=INK)
    insights = [
        "Le charbon pèse 69,9 % de l'empreinte mondiale pour 40,7 % du mix.",
        "South Asia est la région la plus intense (626,8) ; Latin America & "
        "Caribbean la plus propre (273,2).",
        "19 pays dépendent du charbon pour plus de la moitié de leur "
        "électricité.",
    ]
    yy = 4.05
    for text in insights:
        rect(s, 8.82, yy + 0.08, 0.07, 0.07, fill=AMBER)
        one_run(s, 9.0, yy, 3.35, 0.75, text, font=BODY, size=9.2,
                color=INK_SOFT, line_spacing=1.25)
        yy += 0.82
    footer(s, 8)
    notes(s, NOTES[8])

    # 9 — Le poids du charbon ----------------------------------------------
    s = new_slide(prs)
    page_header(s, "POINT CLÉ", "40,7 % du mix, 69,9 % des émissions")

    bar_x, bar_w, bar_h = 0.75, 8.0, 0.62
    one_run(s, bar_x, 1.87, bar_w, 0.2,
            "MIX ÉLECTRIQUE MONDIAL — PART D'UTILISATION (%)",
            font=MONO, size=7.2, color=PINE, bold=True, spc=60)
    ribbon(s, bar_x, 2.12, bar_w, bar_h, MIX_SHARES, SOURCE_HEX)
    cursor = bar_x
    for share, _color in zip(MIX_SHARES, SOURCE_HEX):
        seg_w = bar_w * share / sum(MIX_SHARES)
        if share >= 5:
            one_run(s, cursor, 2.12, seg_w, bar_h, f"{share:.1f} %",
                    font=MONO, size=8.5, color=CHALK, align=PP_ALIGN.CENTER,
                    anchor=MSO_ANCHOR.MIDDLE)
        cursor += seg_w

    one_run(s, bar_x, 3.17, bar_w, 0.2,
            "CONTRIBUTION AUX ÉMISSIONS DE CO₂ (%)",
            font=MONO, size=7.2, color=PINE, bold=True, spc=60)
    ribbon(s, bar_x, 3.42, bar_w, bar_h, EMISSION_SHARES, SOURCE_HEX)
    cursor = bar_x
    for share in EMISSION_SHARES:
        seg_w = bar_w * share / sum(EMISSION_SHARES)
        if share >= 5:
            one_run(s, cursor, 3.42, seg_w, bar_h, f"{share:.1f} %",
                    font=MONO, size=8.5, color=CHALK, align=PP_ALIGN.CENTER,
                    anchor=MSO_ANCHOR.MIDDLE)
        cursor += seg_w

    source_legend(s, bar_x, 4.3, bar_w, text_color=INK_SOFT, size=8)
    one_run(s, bar_x, 5.15, bar_w, 0.5,
            "Réduire le charbon pèse bien plus lourd que réduire une source "
            "déjà bas carbone.",
            font=DISPLAY, size=13.5, color=PINE, italic=True, line_spacing=1.2)
    rect(s, bar_x, 5.9, bar_w, 0.8, fill=CHALK, line=LINE)
    rect(s, bar_x, 5.9, 0.05, 0.8, fill=AMBER)
    one_run(s, bar_x + 0.23, 6.0, 3.4, 0.2,
            "FACTEUR DE CONCENTRATION DU CHARBON", font=MONO, size=6.6,
            color=PINE, bold=True, spc=50)
    one_run(s, bar_x + 0.23, 6.22, 3.2, 0.35, "69,9 ÷ 40,7 = ×1,7",
            font=MONO, size=15, color=INK)
    one_run(s, bar_x + 3.7, 5.98, 4.1, 0.55,
            "Sa part dans les émissions est 1,7 fois supérieure à sa part "
            "dans le mix électrique.",
            font=BODY, size=8.4, color=INK_SOFT, line_spacing=1.25)

    rect(s, 9.0, 1.85, 3.58, 3.9, fill=CHALK, line=LINE)
    rect(s, 9.0, 1.85, 3.58, 0.05, fill=AMBER)
    one_run(s, 9.24, 2.02, 3.1, 0.3, "Le constat", font=DISPLAY, size=15,
            color=INK)
    facts = [
        "Le charbon concentre 69,9 % des émissions pour 40,7 % du mix.",
        "Le nucléaire : 10,6 % du mix, 0,3 % des émissions.",
        "Bas carbone (hydro + renouv. + nucl.) : 32,8 % du mix, moins de 2 % "
        "des émissions.",
    ]
    yy = 2.5
    for text in facts:
        rect(s, 9.24, yy + 0.06, 0.07, 0.07, fill=AMBER)
        one_run(s, 9.42, yy, 2.95, 0.85, text, font=BODY, size=8.8,
                color=INK_SOFT, line_spacing=1.25)
        yy += 0.88
    footer(s, 9)
    notes(s, NOTES[9])

    # 10 — Application ------------------------------------------------------
    s = new_slide(prs)
    page_header(s, "L'APPLICATION", "Un parcours en trois gestes")
    steps = [
        ("1", "Choisir", "Un pays ou une région du monde — 141 pays, 8 régions."),
        ("2", "Lire", "Utilisation, médiane, contribution et part des émissions par source."),
        ("3", "Ajuster", "Puissance en kW → kg CO₂/an → nombre d'arbres."),
    ]
    y = 1.9
    for num, title, detail in steps:
        rect(s, 0.75, y, 0.34, 0.34, fill=AMBER)
        one_run(s, 0.75, y + 0.02, 0.34, 0.3, num, font=MONO, size=11,
                color=INK, bold=True, align=PP_ALIGN.CENTER)
        one_run(s, 1.25, y - 0.02, 3.2, 0.32, title, font=BODY, size=14,
                color=INK, bold=True)
        one_run(s, 1.25, y + 0.3, 3.2, 0.7, detail, font=BODY, size=9.2,
                color=INK_SOFT, line_spacing=1.25)
        y += 1.18
    rect(s, 0.75, 5.55, 3.65, 0.95, fill=PAPER2, line=LINE)
    rect(s, 0.75, 5.55, 0.05, 0.95, fill=AMBER)
    one_run(s, 0.98, 5.68, 3.3, 0.22, "Q4 → Q10", font=MONO, size=7.5,
            color=PINE, bold=True, spc=100)
    one_run(s, 0.98, 5.92, 3.3, 0.5,
            "Contexte, aperçu, sélecteur, tableau, total, annuel, arbres.",
            font=BODY, size=8, color=INK_SOFT, line_spacing=1.2)

    h = picture(s, os.path.join(ASSETS, "home_hero.png"), 4.85, 1.75, 7.5)
    one_run(s, 4.85, 1.75 + h + 0.06, 7.5, 0.25,
            "Accueil — contexte, aperçu du dataset, observations SQL et sélecteur.",
            font=MONO, size=7, color=INK_SOFT, spc=30)
    footer(s, 10)
    notes(s, NOTES[10])

    # 11 — Résultats --------------------------------------------------------
    s = new_slide(prs)
    page_header(s, "RÉSULTATS", "Albanie : 100 % hydraulique, 24 gCO₂/kWh")
    h = picture(s, os.path.join(ASSETS, "result_slide.png"), 0.75, 1.75, 7.2)
    one_run(s, 0.75, 1.75 + h + 0.06, 7.2, 0.25,
            "Résultat — scorecard, tableau par source et passage à l'année.",
            font=MONO, size=7, color=INK_SOFT, spc=30)

    rect(s, 8.3, 1.75, 4.28, 4.95, fill=PINE)
    rect(s, 8.3, 1.75, 4.28, 0.05, fill=AMBER)
    one_run(s, 8.55, 1.95, 3.8, 0.25, "LE CALCUL, PAS À PAS",
            font=MONO, size=7.5, color=AMBER, bold=True, spc=100)
    blocks = [
        ("1 · INTENSITÉ (Q8)", "100 % × 24\n= 24 gCO₂/kWh", AMBER, 2.32, 0.95),
        ("2 · CONVERSION", "= 0,024 kgCO₂/kWh", CHALK, 3.32, 0.75),
        ("3 · ANNUEL (Q9)", "0,024 × 8 760 × 1\n= 210,24 kg CO₂/an", AMBER, 4.12, 0.95),
        ("4 · ARBRES (Q10)", "210,24 ÷ 25 = 8,41\n→ 9 arbres", CHALK, 5.22, 0.95),
    ]
    for label, value, color, yy, hh in blocks:
        one_run(s, 8.55, yy, 3.8, 0.2, label, font=MONO, size=6.8,
                color=MIST_DIM, spc=80)
        one_run(s, 8.55, yy + 0.2, 3.8, hh,
                value, font=MONO, size=13.5, color=color, line_spacing=1.2)
        rect(s, 8.55, yy + 0.2 + hh, 3.8, 0.008, fill=PINE_LINE)
    footer(s, 11)
    notes(s, NOTES[11])

    # 12 — Conclusion -------------------------------------------------------
    s = new_slide(prs, PINE)
    page_header(s, "BILAN", "Un projet SQL de bout en bout", dark=True)
    bullets = [
        "DDL, DML, jointures, sous-requêtes, agrégats et analyse exploratoire.",
        "ETL reproductible : la base est reconstruite automatiquement.",
        "Application Flask testée : routes, cas limites, desktop et mobile.",
        "Résultat vérifié sur l'exemple du sujet : 210,24 kg CO₂ → 9 arbres.",
    ]
    yy = 1.95
    for text in bullets:
        rect(s, 0.75, yy + 0.09, 0.075, 0.075, fill=AMBER)
        one_run(s, 0.98, yy, 6.9, 0.75, text, font=BODY, size=12.5,
                color=MIST, line_spacing=1.25)
        yy += 0.78
    rect(s, 8.25, 1.9, 4.33, 3.5, fill=CHALK)
    rect(s, 8.25, 1.9, 4.33, 0.05, fill=AMBER)
    one_run(s, 8.5, 2.1, 3.8, 0.22, "PERSPECTIVES", font=MONO, size=7.5,
            color=PINE, bold=True, spc=100)
    perspectives = [
        "Passer à MySQL en production.",
        "Données plus récentes et consommation réelle par pays.",
        "Ajouter des sources et des comparaisons.",
        "Tests automatisés (pytest).",
    ]
    yy = 2.45
    for text in perspectives:
        rect(s, 8.5, yy + 0.08, 0.065, 0.065, fill=AMBER)
        one_run(s, 8.66, yy, 3.6, 0.55, text, font=BODY, size=9.2,
                color=INK_SOFT, line_spacing=1.2)
        yy += 0.62
    one_run(s, 0.75, 5.35, 4.0, 0.7, "Merci.", font=DISPLAY, size=36,
            color=AMBER, italic=True)
    one_run(s, 0.75, 6.0, 6.0, 0.3, "Questions & échanges", font=MONO,
            size=9, color=MIST, spc=80)
    ribbon(s, 0.75, 6.55, 11.83, 0.14, EMISSION_SHARES, SOURCE_HEX)
    footer(s, 12, dark=True)
    notes(s, NOTES[12])

    prs.save(OUTPUT)
    print("Présentation générée :", OUTPUT)

    notes_path = os.path.join(BASE_DIR, "notes_presentation.md")
    with open(notes_path, "w", encoding="utf-8") as handle:
        handle.write("# Notes orateur — Carbone/kWh\n\n")
        handle.write(
            "Présentation de 12 slides, environ 15 minutes. "
            "Notes détaillées par slide, puis mémo chiffres et commandes.\n\n"
        )
        for number in range(1, TOTAL_SLIDES + 1):
            handle.write(f"## Slide {number}\n\n{NOTES[number]}\n\n---\n\n")
        handle.write(MEMO)
    print("Notes générées :", notes_path)


if __name__ == "__main__":
    build()
