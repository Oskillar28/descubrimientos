"""Ilustraciones propias del estudio del RMS Titanic (matplotlib).

Uso:  python3 scripts/figuras.py es figs
      python3 scripts/figuras.py en figs_en

Datos del README: §1 (ficha técnica: botes y personas), §7 (expediciones) y
§11 (entorno a ~3.800 m: presión, luz, temperatura). Las profundidades de los
otros estudios salen de sus propios README.
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

LANG = sys.argv[1] if len(sys.argv) > 1 else "es"
OUT = sys.argv[2] if len(sys.argv) > 2 else ("figs" if LANG == "es" else "figs_en")
os.makedirs(OUT, exist_ok=True)
T = (lambda es, en: es if LANG == "es" else en)
miles = (lambda v: f"{v:,}".replace(",", ".") if LANG == "es" else f"{v:,}")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 12})
INK = "#1f2d3a"; DEEP = "#0b3d5c"; ACC = "#d64545"; WARN = "#f08a24"; OK = "#2f8f5b"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. A qué profundidad está el Titanic ----------
def column(ax, top, bottom):
    zones = [(0, 200, "#8fd3f4"), (200, 1000, "#3d8bbd"), (1000, 4000, "#0b2740")]
    for a, b, c in zones:
        a2, b2 = max(a, top), min(b, bottom)
        if a2 < b2: ax.add_patch(Rectangle((0, -b2), 0.35, b2 - a2, fc=c, ec="none"))
    ax.set_xlim(0, 1.5); ax.set_ylim(-bottom, -top); ax.set_xticks([])
    for s_ in ("top", "right", "bottom"): ax.spines[s_].set_visible(False)

def mark(ax, d, t, c=INK, bold=False):
    ax.plot([0.35, 0.42], [-d, -d], color=c, lw=1.5)
    ax.text(0.45, -d, t, va="center", fontsize=8.5, color=c, fontweight="bold" if bold else "normal")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 7.2), gridspec_kw=dict(width_ratios=[1.15, 1], wspace=0.45))
column(a1, 0, 4000)
a1.add_patch(Rectangle((0, -4000), 0.35, 140, fc="#6b5a33", ec="none"))
mark(a1, 100, T("Zona iluminada (0–200 m)", "Sunlit zone (0–200 m)"), "#3d8bbd")
mark(a1, 600, T("Zona de penumbra (200–1.000 m)", "Twilight zone (200–1,000 m)"), "#3d8bbd")
mark(a1, 828, T("Altura del Burj Khalifa (828 m)", "Height of the Burj Khalifa (828 m)"))
mark(a1, 2000, T("Oscuridad total: la luz no pasa\nde unos 1.000 m", "Total darkness: light does not\nreach beyond ~1,000 m"), "#0b2740")
mark(a1, 3800, T("RMS Titanic · ~3.800 m\n~381 bar · 1–4 °C", "RMS Titanic · ~3,800 m\n~381 bar · 1–4 °C"), ACC, True)
a1.add_patch(Rectangle((0, -300), 0.35, 300, fill=False, ec=WARN, lw=1.5))
a1.set_yticks([-v for v in range(0, 4001, 500)]); a1.set_yticklabels([miles(v) for v in range(0, 4001, 500)])
a1.set_ylabel(T("Profundidad (m)", "Depth (m)")); a1.set_title(T("Escala real (0–4.000 m)", "True scale (0–4,000 m)"))
column(a2, 0, 300)
mark(a2, 30, T("SS Thistlegorm (~30 m)", "SS Thistlegorm (~30 m)"))
mark(a2, 40, T("Límite del buceo recreativo (~40 m)", "Recreational diving limit (~40 m)"), WARN)
mark(a2, 120, T("HMHS Britannic (~120 m)", "HMHS Britannic (~120 m)"))
mark(a2, 282, T("Récord humano con botellas\n(Zacatón, 282 m)", "Human scuba record\n(Zacatón, 282 m)"))
a2.set_yticks([-v for v in range(0, 301, 50)]); a2.set_yticklabels([str(v) for v in range(0, 301, 50)])
a2.set_title(T("Zoom: los primeros 300 m", "Zoom: the first 300 m"), color=WARN)
fig.suptitle(T("A qué profundidad está el Titanic", "How deep the Titanic lies"), fontweight="bold", fontsize=13)
save(fig, "profundidad_titanic")

# ---------- 2. Botes salvavidas frente a personas ----------
vals = [(T("Plazas en los\n20 botes", "Seats in the\n20 lifeboats"), 1178, OK), (T("Personas a bordo\n(abril de 1912)", "People on board\n(April 1912)"), 2208, ACC),
        (T("Capacidad máxima\ndel barco", "Ship's maximum\ncapacity"), 3300, "#7fa7c2")]
fig, ax = plt.subplots(figsize=(8, 4.4))
ax.bar(range(3), [v for _, v, _ in vals], color=[c for _, _, c in vals], width=0.58)
for i, (_, v, _) in enumerate(vals): ax.text(i, v + 60, ("~" if i else "") + miles(v), ha="center", fontsize=10, fontweight="bold")
ax.set_xticks(range(3)); ax.set_xticklabels([n for n, _, _ in vals]); ax.set_ylim(0, 3700)
ax.set_ylabel(T("Personas", "People"))
ax.set_title(T("Los botes no alcanzaban ni para la mitad de los que iban a bordo", "The lifeboats could not take even half of those on board"))
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "botes_salvavidas")

# ---------- 3. Cronología de las bajadas (§7) ----------
ev = [(1985, T("Descubrimiento\n(Ballard y Michel)", "Discovery\n(Ballard & Michel)"), OK), (1986, T("Primeras personas\n(Alvin)", "First people\n(Alvin)"), DEEP),
      (1987, T("1.800 objetos\n(polémico)", "1,800 objects\n(controversial)"), WARN), (1995, T("Cameron\n(película)", "Cameron\n(film)"), DEEP),
      (1996, T("Izado fallido\ndel casco", "Failed hull\nlift"), ACC), (1998, T("«The Big\nPiece» izada", "'The Big\nPiece' raised"), DEEP),
      (2010, T("Primer mapa\ncompleto", "First full\nmap"), OK), (2022, T("Escaneo 3D\ncompleto", "Full 3D\nscan"), OK),
      (2023, T("Implosión del\nTitan (5 muertos)", "Titan implosion\n(5 dead)"), ACC), (2024, T("Cae la barandilla\nde proa", "Bow railing\nhas fallen"), WARN),
      (2026, T("Bloqueada la\nsubasta", "Auction\nblocked"), DEEP)]
fig, ax = plt.subplots(figsize=(13, 3.8))
ax.axhline(0, color=DEEP, lw=2)
for k, (yr, txt, c) in enumerate(ev):
    up = 1 if k % 2 == 0 else -1
    ax.plot(k, 0, "o", color=c, ms=8); ax.plot([k, k], [0, 0.5 * up], color=c, lw=0.8)
    ax.text(k, 0.58 * up, f"{yr}\n{txt}" if up > 0 else f"{txt}\n{yr}", ha="center", va="bottom" if up > 0 else "top", fontsize=8.5, color=c)
ax.set_xlim(-0.7, len(ev) - 0.3); ax.set_ylim(-1.9, 1.9); ax.axis("off")
ax.set_title(T("Las bajadas al Titanic (1985–2026, sin escala de tiempo): verde éxito · rojo fracaso · naranja polémico",
               "Descents to the Titanic (1985–2026, not to time scale): green success · red failure · orange controversial"))
save(fig, "cronologia_bajadas")
