"""Ilustraciones propias del estudio del Zacatón (matplotlib).

Uso:  python3 scripts/figuras.py es figs
      python3 scripts/figuras.py en figs_en

Datos del README: §1–2 (medidas), §6 (inmersiones documentadas) y §8.2
(ppO2 y densidad de las mezclas a 268 m, cálculo propio a 30 °C).
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import numpy as np

LANG = sys.argv[1] if len(sys.argv) > 1 else "es"
OUT = sys.argv[2] if len(sys.argv) > 2 else ("figs" if LANG == "es" else "figs_en")
os.makedirs(OUT, exist_ok=True)
T = (lambda es, en: es if LANG == "es" else en)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 12})
WATER = "#cfe6f2"; ROCK = "#d9cdb4"; EDGE = "#8a7a5c"; INK = "#1f2d3a"; DEEP = "#0b3d5c"; ACC = "#d64545"; WARN = "#f08a24"; OK = "#2f8f5b"
num = (lambda v, d=1: f"{v:.{d}f}".replace(".", ",") if LANG == "es" else f"{v:.{d}f}")


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. Corte del cenote (escala vertical real, horizontal aproximada) ----------
fig, ax = plt.subplots(figsize=(8.2, 8.6))
ax.set_xlim(-130, 130); ax.set_ylim(-335, 30)
ax.add_patch(Rectangle((-130, -335), 260, 365, fc=ROCK, ec="none"))
ax.add_patch(Rectangle((-130, 18), 260, 12, fc="#e7efd6", ec="none"))
ax.add_patch(Rectangle((-55, 0), 110, 18, fc="white", ec=EDGE))
wall_l = [(-55, 0), (-58, -80), (-52, -160), (-56, -240), (-55, -319)]
wall_r = [(55, -276), (56, -200), (52, -120), (57, -40), (55, 0)]
ax.add_patch(Polygon(wall_l + wall_r, closed=True, fc=WATER, ec=EDGE, lw=1.1))
ax.plot([-55, 55], [-319, -276], color="#8c7a5a", lw=4)
ax.text(0, 22, T("Pared seca 16–20 m", "Dry wall 16–20 m"), ha="center", fontsize=8.5, color=INK)
ax.annotate("", (-75, 0), (-75, -319), arrowprops=dict(arrowstyle="<->", color=DEEP))
ax.text(-78, -160, T("319 m de agua\n(DEPTHX, 2007)", "319 m of water\n(DEPTHX, 2007)"), ha="right", va="center", fontsize=8.5, color=DEEP)
ax.annotate("", (-55, -8), (55, -8), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
ax.text(0, -16, T("~105–110 m de diámetro · agua a ~30 °C", "~105–110 m across · water at ~30 °C"), ha="center", fontsize=8, color=INK)
ax.text(-50, -330, T("fondo NO −319 m", "NW floor −319 m"), fontsize=8, color=EDGE)
ax.text(52, -300, T("fondo SE −276 m", "SE floor −276 m"), fontsize=8, color="#5a4c32", ha="right")
marks = [(-169, "#7fa7c2", T("Ann Kristovich · 169 m (1993, récord femenino)", "Ann Kristovich · 169 m (1993, women's record)")),
         (-220, DEEP, T("Sheck Exley · 220 m (1993)", "Sheck Exley · 220 m (1993)")),
         (-227, DEEP, T("Jim Bowden · 227 m (1993)", "Jim Bowden · 227 m (1993)")),
         (-272, ACC, T("Sheck Exley muere · 268–276 m (1994)", "Sheck Exley dies · 268–276 m (1994)")),
         (-282, OK, T("Jim Bowden · 282 m (1994, récord)", "Jim Bowden · 282 m (1994, record)"))]
for k, (y, c, t) in enumerate(marks):
    x = -20 + 10 * k
    ax.plot([x, x], [0, y], color=c, lw=0.8, ls=":")
    ax.plot(x, y, "o", color=c, ms=6)
    ax.text(62, y if y not in (-220, -227) else (y + 5 if y == -220 else y - 5), t, fontsize=8, color=c, va="center")
    ax.plot([x, 60], [y, y if y not in (-220, -227) else (y + 5 if y == -220 else y - 5)], color=c, lw=0.5)
ax.set_yticks([0, -50, -100, -150, -200, -250, -300]); ax.set_yticklabels(["0", "50", "100", "150", "200", "250", "300"])
ax.set_ylabel(T("Profundidad bajo el agua (m)", "Depth below the water (m)")); ax.set_xticks([])
ax.set_title(T("El Zacatón: corte esquemático", "Zacatón: schematic section"))
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
save(fig, "corte_zacaton")

# ---------- 2. Inmersiones documentadas (§6) ----------
dives = [("1993", "Bowden", 79, DEEP), ("1993", "Exley", 124, DEEP), ("1993", "Bowden", 154, DEEP), ("1993", "Exley", 220, DEEP),
         ("1993", "Kristovich", 169, DEEP), ("1993", "Bowden", 227, DEEP), ("1994", "Bowden", 125, DEEP), ("1994", "Exley", 128, DEEP),
         ("6/4/1994", T("Bowden (récord, con lesión)", "Bowden (record, injured)"), 282, WARN),
         ("6/4/1994", T("Exley (muere)", "Exley (dies)"), 272, ACC), ("2007", T("Robot DEPTHX", "DEPTHX robot"), 319, OK)]
fig, ax = plt.subplots(figsize=(9, 5.2))
y = np.arange(len(dives))
ax.barh(y, [d[2] for d in dives], color=[d[3] for d in dives], height=0.62)
for yi, (yr, who, dep, c) in zip(y, dives):
    lab = T("268–276 m", "268–276 m") if dep == 272 else f"{dep} m"
    ax.text(dep + 3, yi, lab, va="center", fontsize=8.5, color=INK)
ax.set_yticks(y); ax.set_yticklabels([f"{d[0]} · {d[1]}" for d in dives], fontsize=8.5); ax.invert_yaxis()
ax.axvline(319, color=EDGE, lw=1, ls="--")
ax.set_xlim(0, 360); ax.set_xlabel(T("Profundidad (m)", "Depth (m)"))
ax.set_title(T("Inmersiones documentadas en el Zacatón: ninguna persona ha tocado el fondo", "Documented dives in Zacatón: no person has reached the floor"))
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "inmersiones")

# ---------- 3. Las mezclas a 268 m (§8.2) ----------
# Fracciones (O2, He) que reproducen las cifras del §8.2: fondo 6 % O2 / 65 % He; viaje 10,5 % O2 / 50 % He.
R = 0.08314; Tk = 303.15
P = 1.013 + 0.0979 * 268
mezclas = [(T("Mezcla de fondo\n(trimix 6/29)", "Bottom mix\n(trimix 6/29)"), 0.06, 0.65),
           (T("Mezcla de viaje\n(trimix 10,5/50)", "Travel mix\n(trimix 10.5/50)"), 0.105, 0.50),
           (T("Aire", "Air"), 0.21, 0.0)]
ppo2 = [P * o for _, o, _ in mezclas]
dens = [P * (o * 32 + h * 4 + (1 - o - h) * 28) / (R * Tk) for _, o, h in mezclas]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.4))
x = np.arange(len(mezclas)); cols = [DEEP, WARN, "#999"]
a1.bar(x, ppo2, color=cols, width=0.6)
a1.axhspan(1.4, 1.6, color=OK, alpha=0.2); a1.text(-0.45, 2.0, T("límite 1,4–1,6 bar", "limit 1.4–1.6 bar"), fontsize=8, color=OK)
for xi, v in zip(x, ppo2): a1.text(xi, v + 0.1, num(v, 2) + " bar", ha="center", fontsize=8.5)
a1.set_xticks(x); a1.set_xticklabels([m[0] for m in mezclas], fontsize=8.5); a1.set_ylabel(T("ppO₂ (bar)", "ppO₂ (bar)"))
a1.set_title(T("Oxígeno a 268 m", "Oxygen at 268 m"))
a2.bar(x, dens, color=cols, width=0.6)
a2.axhline(6.2, color=ACC, lw=1.2); a2.text(-0.4, 7.0, T("máximo 6,2 g/L", "maximum 6.2 g/L"), fontsize=8, color=ACC)
for xi, v in zip(x, dens): a2.text(xi, v + 0.6, num(v) + " g/L", ha="center", fontsize=8.5)
a2.set_xticks(x); a2.set_xticklabels([m[0] for m in mezclas], fontsize=8.5); a2.set_ylabel(T("Densidad (g/L)", "Density (g/L)"))
a2.set_title(T("Densidad del gas a 268 m", "Gas density at 268 m"))
for a in (a1, a2):
    for s in ("top", "right"): a.spines[s].set_visible(False)
fig.suptitle(T(f"Las mezclas de Sheck Exley a 268 m ({num(P)} bar, agua dulce a 30 °C)", f"Sheck Exley's mixes at 268 m ({num(P)} bar, fresh water at 30 °C)"), fontweight="bold")
fig.text(0.01, -0.02, T("Cálculo propio con la ecuación de los gases ideales (§8.2). El aire no se respiraba: es solo referencia.",
                        "Own calculation with the ideal gas law (§8.2). Air was not breathed: reference only."), fontsize=8, color="#555", style="italic")
fig.tight_layout()
save(fig, "mezclas_268m")
print("ppO2", [round(v, 2) for v in ppo2], "dens", [round(v, 1) for v in dens])
