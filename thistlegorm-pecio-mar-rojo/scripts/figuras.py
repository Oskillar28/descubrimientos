"""Ilustraciones propias del estudio del SS Thistlegorm (matplotlib).

Uso:  python3 scripts/figuras.py es figs
      python3 scripts/figuras.py en figs_en

Datos del README: §1 (eslora 126,5 m, fondo ~30–32 m, cubierta ~16–17 m),
§4–5 (bombas en la bodega 4; vehículos en las bodegas 1 y 2), §8.1 (estimación
propia de buceadores) y §13 (cambios medidos entre 2017 y 2022).
El perfil es un esquema: proporciones aproximadas.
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
num = (lambda v, d=1: f"{v:.{d}f}".replace(".", ",") if LANG == "es" else f"{v:.{d}f}")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 12})
SEA = "#cfe6f2"; SAND = "#e3d5b3"; INK = "#1f2d3a"; DEEP = "#0b3d5c"; ACC = "#d64545"; WARN = "#f08a24"; OK = "#2f8f5b"; HULL = "#4a4a4a"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. Perfil del pecio ----------
fig, ax = plt.subplots(figsize=(11, 4.8))
ax.set_xlim(-8, 150); ax.set_ylim(-35, 2)
ax.add_patch(Rectangle((-8, -35), 158, 37, fc=SEA, ec="none"))
ax.add_patch(Rectangle((-8, -35), 158, 4, fc=SAND, ec="none"))
ax.plot([-8, 150], [0, 0], color=DEEP)
# proa a la izquierda; casco hasta la bodega 3, superestructura, bodega 4 rota, popa desplazada
bow = [(0, -17), (4, -31), (78, -31), (78, -18), (0, -16)]
ax.add_patch(Polygon(bow, closed=True, fc=HULL, ec="black", lw=0.8))
ax.add_patch(Rectangle((52, -18), 22, -0.01 + 4, fc="#6a6a6a", ec="black", lw=0.6))   # superestructura
ax.add_patch(Rectangle((54, -14), 16, 2.5, fc="#6a6a6a", ec="black", lw=0.6))
for k, x0 in enumerate((8, 24, 38)):
    ax.add_patch(Rectangle((x0, -29.5), 12, 10, fc="#7d7d7d", ec="#2b2b2b", lw=0.6))
    ax.text(x0 + 6, -24.5, T(f"Bodega {k + 1}", f"Hold {k + 1}"), ha="center", va="center", fontsize=7.5, color="white")
# zona rota (bodega 4) y popa desplazada
rng = np.random.default_rng(3)
for _ in range(45):
    x = rng.uniform(80, 102); y = rng.uniform(-31, -25)
    ax.add_patch(Rectangle((x, y), rng.uniform(0.6, 2.2), rng.uniform(0.4, 1.2), angle=rng.uniform(0, 90), fc="#5a5a5a", ec="none"))
stern = [(104, -31), (126.5, -31), (126.5, -22), (118, -20), (104, -24)]
ax.add_patch(Polygon(stern, closed=True, fc=HULL, ec="black", lw=0.8))
ax.text(91, -22.5, T("Bodega 4: aquí cayeron\nlas dos bombas (1941)", "Hold 4: where the two\nbombs struck (1941)"), ha="center", fontsize=8, color=ACC)
ax.text(116, -18.5, T("popa desplazada\n~7 m", "stern shifted\n~7 m"), ha="center", fontsize=7.5, color=INK)
ax.axhline(-16.5, color=WARN, lw=0.8, ls="--"); ax.text(128, -16, T("cubierta ~16–17 m", "deck ~16–17 m"), fontsize=8, color=WARN)
ax.text(128, -30, T("arena ~30–32 m", "sand ~30–32 m"), fontsize=8, color="#6b5a33")
ax.text(26, -13, T("Bodegas 1 y 2: camiones, motos, botas…\n(la inmersión interior)", "Holds 1 and 2: lorries, motorbikes, boots…\n(the penetration dive)"), ha="center", fontsize=8, color=DEEP)
ax.annotate("", (0, -33.5), (126.5, -33.5), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.7))
ax.text(63, -34.6, T("126,5 m de eslora", "126.5 m long"), ha="center", va="top", fontsize=8, color=INK)
ax.set_yticks([0, -10, -20, -30]); ax.set_yticklabels(["0", "10", "20", "30"]); ax.set_ylabel(T("Profundidad (m)", "Depth (m)"))
ax.set_xticks([]); ax.set_title(T("SS Thistlegorm: perfil esquemático del pecio", "SS Thistlegorm: schematic profile of the wreck"))
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
save(fig, "perfil_pecio")

# ---------- 2. Estimación de buceadores 1992–2026 (§8.1) ----------
esc = [(T("Bajo\n30.000 al año", "Low\n30,000 a year"), 30000), (T("Medio (~200 al día)\n73.000 al año", "Medium (~200 a day)\n73,000 a year"), 73000),
       (T("Alto\n175.000 al año", "High\n175,000 a year"), 175000)]
tot = [v * 34 / 1e6 for _, v in esc]
fig, ax = plt.subplots(figsize=(8, 4.4))
ax.bar(range(3), tot, color=["#7fa7c2", DEEP, ACC], width=0.58)
for i, v in enumerate(tot): ax.text(i, v + 0.15, T(f"~{num(v)} millones", f"~{num(v)} million"), ha="center", fontsize=9.5, fontweight="bold")
ax.set_xticks(range(3)); ax.set_xticklabels([e[0] for e in esc], fontsize=9)
ax.set_ylabel(T("Buceadores en 34 años (millones)", "Divers over 34 years (millions)")); ax.set_ylim(0, 7)
ax.set_title(T("¿Cuántas veces se ha buceado desde 1992? (estimación propia)", "How many times has it been dived since 1992? (own estimate)"))
ax.text(0, -0.24, T("Supone visitas iguales cada año (no es cierto: crisis de 2011, 2015 y 2020). Confianza en el orden de magnitud: 0,6.",
                    "Assumes equal visits every year (not true: crises of 2011, 2015 and 2020). Confidence in the order of magnitude: 0.6."),
        transform=ax.transAxes, fontsize=7.8, color="#555", style="italic", va="top")
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "estimacion_buceadores")

# ---------- 3. Lo que se ha medido entre 2017 y 2022 (§13) ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2))
a1.bar([0, 1], [10.9, 21.9], color=["#7fa7c2", ACC], width=0.55)
for i, v in enumerate((10.9, 21.9)): a1.text(i, v + 0.5, f"{num(v)} ha", ha="center", fontsize=9.5, fontweight="bold")
a1.set_xticks([0, 1]); a1.set_xticklabels(["2017", T("2022 (al menos)", "2022 (at least)")])
a1.set_ylim(0, 26); a1.set_title(T("Campo de restos", "Debris field"))
theta = np.linspace(0, 2 * np.pi, 200)
a2.fill(317 / 2 * np.cos(theta), 317 / 2 * np.sin(theta), color="#cfd8dc", label=T("Diseño: ~317 mm", "Design: ~317 mm"))
a2.fill(203 / 2 * np.cos(theta), 203 / 2 * np.sin(theta), color=WARN, label=T("Medido: 203 mm", "Measured: 203 mm"))
a2.text(0, 0, T("−59 %\nde sección", "−59 %\nof section"), ha="center", va="center", fontsize=10, fontweight="bold", color="white")
a2.set_aspect("equal"); a2.axis("off"); a2.legend(loc="lower center", bbox_to_anchor=(0.5, -0.2), ncol=2, fontsize=8.5, frameon=False)
a2.set_title(T("Eje de la hélice (punto más fino)", "Propeller shaft (thinnest point)"))
for s in ("top", "right"): a1.spines[s].set_visible(False)
fig.suptitle(T("Cómo se está deshaciendo: dos medidas de Brown y Henderson (2025)", "Falling apart: two measurements by Brown and Henderson (2025)"), fontweight="bold")
fig.tight_layout()
save(fig, "deterioro")
