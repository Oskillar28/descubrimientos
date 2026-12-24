"""Ilustraciones propias del estudio del Faro de Alejandría (matplotlib).

Uso:  python3 scripts/figuras.py es figs
      python3 scripts/figuras.py en figs_en

Datos del README: §1 (ficha técnica), §4.1 (alturas propuestas), §5–6 (historia
y terremotos) y §7 (bajadas). Las alturas de referencia (Gran Pirámide ~146 m
original, Estatua de la Libertad ~93 m con pedestal, Torre de Hércules ~55 m)
son valores muy conocidos que se usan solo para comparar.
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, RegularPolygon
import numpy as np

LANG = sys.argv[1] if len(sys.argv) > 1 else "es"
OUT = sys.argv[2] if len(sys.argv) > 2 else ("figs" if LANG == "es" else "figs_en")
os.makedirs(OUT, exist_ok=True)
T = (lambda es, en: es if LANG == "es" else en)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 12})
INK = "#1f2d3a"; DEEP = "#0b3d5c"; ACC = "#d64545"; WARN = "#f08a24"; OK = "#2f8f5b"; STONE = "#d9cdb4"; EDGE = "#8a7a5c"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. ¿Cuánto medía? (§4.1) ----------
h = [(T("Historiadores\nmodernos (mín.)", "Modern\nhistorians (min.)"), 100, "#c9b88f"),
     (T("Modelo PHAROS\n(2026)", "PHAROS model\n(2026)"), 103, ACC),
     (T("Fuentes árabes\n(máx.)", "Arabic sources\n(max.)"), 118, "#c9b88f"),
     (T("Historiadores\nmodernos (máx.)", "Modern\nhistorians (max.)"), 140, "#c9b88f"),
     (T("Al-Idrisi\n(1154)", "Al-Idrisi\n(1154)"), 162, "#e6dcc4"),
     (T("Gran Pirámide\n(original)", "Great Pyramid\n(original)"), 146, "#9aa7b0"),
     (T("Estatua de la Libertad\n(con pedestal)", "Statue of Liberty\n(with pedestal)"), 93, "#9aa7b0"),
     (T("Torre de Hércules\n(A Coruña)", "Tower of Hercules\n(A Coruña)"), 55, "#9aa7b0")]
fig, ax = plt.subplots(figsize=(12.5, 4.8))
x = np.arange(len(h))
ax.bar(x, [v for _, v, _ in h], color=[c for _, _, c in h], width=0.62, edgecolor=EDGE, linewidth=0.5)
for xi, (_, v, _) in zip(x, h): ax.text(xi, v + 3, f"~{v} m", ha="center", fontsize=9, fontweight="bold" if v == 103 else "normal")
ax.axvline(4.5, color="#bbb", lw=1, ls="--")
ax.text(2, 182, T("Alturas propuestas para el Faro", "Heights proposed for the Lighthouse"), ha="center", fontsize=9, color=EDGE)
ax.text(6, 182, T("Referencias para comparar", "References for comparison"), ha="center", fontsize=9, color="#667")
ax.set_xticks(x); ax.set_xticklabels([n for n, _, _ in h], fontsize=8); ax.set_ylim(0, 195)
ax.set_ylabel(T("Altura (m)", "Height (m)"))
ax.set_title(T("¿Cuánto medía el Faro? Las estimaciones van de ~100 a ~140 m", "How tall was the Lighthouse? Estimates range from ~100 to ~140 m"))
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "alturas")

# ---------- 2. Esquema de los tres cuerpos (proporciones ilustrativas) ----------
fig, ax = plt.subplots(figsize=(5.4, 7.6))
ax.add_patch(Rectangle((-15, 0), 30, 58, fc=STONE, ec=EDGE))                          # cuerpo cuadrado
ax.add_patch(Polygon([(-10, 58), (10, 58), (8.5, 86), (-8.5, 86)], closed=True, fc="#e4d9bf", ec=EDGE))  # octogonal
ax.add_patch(Rectangle((-5, 86), 10, 11, fc="#efe6d1", ec=EDGE))                       # cilíndrico
ax.add_patch(Polygon([(-5, 97), (5, 97), (0, 103)], closed=True, fc="#f4c542", ec=EDGE))  # linterna / estatua
for y in range(6, 58, 8):
    for xx in (-9, 0, 9): ax.add_patch(Rectangle((xx - 1, y), 2, 3, fc="#7a6a48", ec="none"))
ax.add_patch(Rectangle((-30, -3), 60, 3, fc="#cfe6f2", ec="none"))
lab = dict(fontsize=8.5, color=INK, va="center")
ax.text(17, 29, T("Cuerpo cuadrado\n(base ~30 × 30 m)", "Square section\n(base ~30 × 30 m)"), **lab)
ax.text(12, 72, T("Cuerpo octogonal", "Octagonal section"), **lab)
ax.text(7, 91.5, T("Cuerpo cilíndrico", "Cylindrical section"), **lab)
ax.text(6, 101, T("Fuego / estatua", "Fire / statue"), **lab)
ax.annotate("", (-22, 0), (-22, 103), arrowprops=dict(arrowstyle="<->", color=ACC))
ax.text(-23.5, 52, T("~103 m\n(PHAROS, 2026)", "~103 m\n(PHAROS, 2026)"), ha="right", va="center", fontsize=9, color=ACC, fontweight="bold")
ax.set_xlim(-42, 42); ax.set_ylim(-5, 110); ax.set_aspect("equal"); ax.axis("off")
ax.set_title(T("Los tres cuerpos del Faro\n(proporciones ilustrativas)", "The Lighthouse's three sections\n(illustrative proportions)"))
save(fig, "esquema_torre")

# ---------- 3. 1.600 años de pie y 30 de exploración ----------
ev = [("~280 " + T("a. C.", "BC"), T("Terminado\n(Ptolomeo II)", "Completed\n(Ptolemy II)"), OK),
      ("796", T("Terremoto", "Earthquake"), WARN), ("951/956", T("Terremoto", "Earthquake"), WARN),
      ("1303", T("Terremoto", "Earthquake"), ACC), ("1323", T("Terremoto", "Earthquake"), ACC),
      ("1349", T("Ruina\n(Ibn Battuta)", "Ruin\n(Ibn Battuta)"), ACC), ("1477–80", T("Ciudadela de\nQaitbay", "Qaitbay\nCitadel"), DEEP),
      ("1961", T("Abu el-Saadat\nhalla restos", "Abu el-Saadat\nfinds remains"), OK), ("1968", T("Honor Frost\n(UNESCO)", "Honor Frost\n(UNESCO)"), DEEP),
      ("1993", T("Bloques de\nhormigón", "Concrete\nblocks dumped"), ACC), ("1994–95", T("Excavación\nde urgencia", "Rescue\nexcavation"), OK),
      ("2022", T("Gemelo digital\n(PHAROS)", "Digital twin\n(PHAROS)"), DEEP), ("2025", T("Se sacan 22\nbloques", "22 blocks\nraised"), WARN)]
fig, ax = plt.subplots(figsize=(14, 3.9))
ax.axhline(0, color=DEEP, lw=2)
for k, (yr, txt, c) in enumerate(ev):
    up = 1 if k % 2 == 0 else -1
    ax.plot(k, 0, "o", color=c, ms=8); ax.plot([k, k], [0, 0.5 * up], color=c, lw=0.8)
    ax.text(k, 0.58 * up, f"{yr}\n{txt}" if up > 0 else f"{txt}\n{yr}", ha="center", va="bottom" if up > 0 else "top", fontsize=8.3, color=c)
ax.set_xlim(-0.7, len(ev) - 0.3); ax.set_ylim(-1.9, 1.9); ax.axis("off")
ax.set_title(T("Del Faro en pie a las ruinas bajo el agua (sin escala de tiempo)", "From standing Lighthouse to underwater ruins (not to time scale)"))
save(fig, "cronologia")
