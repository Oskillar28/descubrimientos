"""Ilustraciones propias del estudio de Agnes Milowka y Tank Cave (matplotlib).

Uso:  python3 scripts/figuras.py es figs
      python3 scripts/figuras.py en figs_en

Todos los valores salen del README (§2, §4, §6). Los esquemas NO están a escala
y los minutos de gas son un EJEMPLO con botellas típicas, no los datos reales.
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyBboxPatch, Rectangle
import numpy as np

LANG = sys.argv[1] if len(sys.argv) > 1 else "es"
OUT = sys.argv[2] if len(sys.argv) > 2 else ("figs" if LANG == "es" else "figs_en")
os.makedirs(OUT, exist_ok=True)
T = (lambda es, en: es if LANG == "es" else en)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 12})
WATER = "#cfe6f2"; ROCK = "#d9cdb4"; EDGE = "#8a7a5c"; INK = "#1f2d3a"
DEEP = "#0b3d5c"; ACC = "#d64545"; WARN = "#f08a24"; OK = "#2f8f5b"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. Corte esquemático (no a escala) ----------
fig, ax = plt.subplots(figsize=(10, 4.4))
ax.set_xlim(-40, 640); ax.set_ylim(-26, 7)
ax.add_patch(Rectangle((-40, -26), 680, 33, fc=ROCK, ec="none"))
ax.add_patch(Rectangle((-40, 0), 680, 7, fc="#eef5e6", ec="none"))
ax.plot([-40, 640], [0, 0], color=EDGE, lw=1)
# pozo de entrada y galería
x = [0, 0, 20, 120, 200, 260, 330, 400, 455, 470, 480, 495, 505, 520, 540, 600, 600, 540, 520, 505, 495, 480, 470, 455, 400, 330, 260, 200, 120, 20, 12, 12]
top = [0, -6, -9, -8, -10, -9, -11, -10, -12, -15.2, -12.5, -15.4, -12.8, -15.6, -13, -14, -20.5, -20, -16.8, -19.5, -16.9, -19.6, -17.1, -19, -17, -18, -16, -17, -15, -12, -8, 0]
ax.add_patch(Polygon(np.c_[x, top], closed=True, fc=WATER, ec=EDGE, lw=1.1))
ax.text(30, 3.2, T("Entrada\n(bajo el antiguo depósito)", "Entrance\n(under the old tank)"), ha="left", fontsize=8.5, color=INK)
# hilo guía
gx = np.array([6, 20, 120, 200, 260, 330, 400, 455, 487, 520, 560])
gy = np.array([-3, -10.5, -11.5, -13.5, -12.5, -14.5, -13.5, -15.5, -16, -16, -17])
ax.plot(gx, gy, color="#e6b800", lw=1.2, ls="--")
ax.text(150, -13.5, T("hilo guía", "guideline"), fontsize=8, color="#8a6d00")
# restricciones
for rx in (470, 487, 512):
    ax.annotate("", (rx, -15.5), (rx, -21.8), arrowprops=dict(arrowstyle="->", color=WARN, lw=1.2))
ax.text(490, -24, T("serie de restricciones", "series of restrictions"), ha="center", fontsize=8.5, color=WARN, fontweight="bold")
# botella dejada
ax.add_patch(FancyBboxPatch((440, -17.4), 12, 2.2, boxstyle="round,pad=0.2", fc="#9aa7b0", ec=INK, lw=0.8))
ax.annotate(T("botella dejada atrás\n(staging)", "cylinder left behind\n(staging)"), (446, -15.2), (375, -3.5), fontsize=8.5, color=ACC,
            ha="center", arrowprops=dict(arrowstyle="->", color=ACC, lw=0.9))
# zona aproximada
ax.plot(560, -17, "o", ms=9, mfc="none", mec=ACC, mew=1.6)
ax.annotate(T("zona del accidente\n~550 m · ~20 m (aprox.)", "accident area\n~550 m · ~20 m (approx.)"), (560, -17), (585, -4), fontsize=8.5,
            color=ACC, ha="center", arrowprops=dict(arrowstyle="->", color=ACC, lw=0.9))
ax.set_yticks([0, -5, -10, -15, -20]); ax.set_yticklabels(["0", "5", "10", "15", "20"])
ax.set_ylabel(T("Profundidad (m)", "Depth (m)"))
ax.set_xlabel(T("Distancia desde la entrada (m, aproximada)", "Distance from the entrance (m, approximate)"))
ax.set_title(T("Tank Cave: esquema del recorrido (ilustrativo, no a escala)", "Tank Cave: schematic route (illustrative, not to scale)"))
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "corte_tank_cave")

# ---------- 2. Gas disponible (ejemplo §6.3) ----------
L_BOT = 11 * 230                      # 2.530 L por botella de 11 L a 230 bar
P = 1 + 20 / 10                       # 3 bar a 20 m
casos = [(T("Dos botellas", "Both cylinders"), 2 * L_BOT),
         (T("Una botella llena", "One full cylinder"), L_BOT),
         (T("Una botella al\ntercio de reserva", "One cylinder at\nreserve third"), L_BOT / 3)]
calma = [v / (20 * P) for _, v in casos]
estres = [v / (45 * P) for _, v in casos]
fig, ax = plt.subplots(figsize=(8.4, 4.6))
y = np.arange(len(casos))
ax.barh(y + 0.19, calma, 0.36, color=DEEP, label=T("En calma (20 L/min en superficie)", "Calm (20 L/min at surface)"))
ax.barh(y - 0.19, estres, 0.36, color=ACC, label=T("Con estrés (45 L/min en superficie)", "Under stress (45 L/min at surface)"))
for yi, a, b in zip(y, calma, estres):
    ax.text(a + 1, yi + 0.19, f"{a:.0f} min", va="center", fontsize=9, color=DEEP)
    ax.text(b + 1, yi - 0.19, f"{b:.0f} min", va="center", fontsize=9, color=ACC, fontweight="bold")
ax.set_yticks(y); ax.set_yticklabels([c for c, _ in casos]); ax.invert_yaxis()
ax.set_xlabel(T("Minutos de gas a 20 m (3 bar)", "Minutes of gas at 20 m (3 bar)")); ax.set_xlim(0, 100)
ax.set_title(T("Cuánto dura el gas que llevas encima (ejemplo)", "How long the gas on your body lasts (example)"))
ax.legend(loc="lower right", fontsize=8.5, frameon=False)
ax.text(0, -0.17, T("Ejemplo con botellas de acero de 11 L a 230 bar. No son los datos reales de Agnes, que no se han publicado.",
                    "Example with 11 L steel cylinders at 230 bar. Not Agnes's real data, which have not been published."),
        transform=ax.transAxes, fontsize=8, color="#555", style="italic", va="top")
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "gas_sidemount")

# ---------- 3. Profundidad y presión en la serie ----------
serie = [("Tank Cave\n(Agnes Milowka)", 20), (T("Cueva de Vaavu", "Vaavu cave"), 60), ("Blue Hole\n(Yuri Lipski)", 115),
         ("Britannic\n(Carl Spencer)", 120), ("Plura", 130), ("Boesmansgat", 270), (T("Zacatón\n(Sheck Exley)", "Zacatón\n(Sheck Exley)"), 276)]
fig, ax = plt.subplots(figsize=(9.6, 4.8))
xs = np.arange(len(serie))
cols = [ACC if i == 0 else "#7fa7c2" for i in range(len(serie))]
ax.bar(xs, [d for _, d in serie], color=cols, width=0.62)
for xi, (_, d) in zip(xs, serie):
    ax.text(xi, d + 5, f"{d} m\n{1 + d / 10:.0f} bar", ha="center", va="top", fontsize=8.5, color=INK)
ax.set_xticks(xs); ax.set_xticklabels([n for n, _ in serie], fontsize=8.5)
ax.set_ylabel(T("Profundidad aproximada (m)", "Approximate depth (m)")); ax.set_ylim(0, 335)
ax.invert_yaxis()
ax.set_title(T("Tank Cave frente al resto de la serie: el riesgo no siempre está en la profundidad",
               "Tank Cave vs the rest of the series: the risk is not always depth"))
for s in ("bottom", "right"): ax.spines[s].set_visible(False)
ax.xaxis.tick_top()
save(fig, "profundidad_serie")

# ---------- 4. Cronología de la exploración ----------
hitos = [(1984, T("Primera inmersión\n(~70 m conocidos)", "First dive\n(~70 m known)")),
         (1993, T("Sección Sur\n(>700 m)", "South Section\n(>700 m)")),
         (1994, T("~6 km, casi todo\nen sidemount", "~6 km, almost all\nin sidemount")),
         (2010, T("CDAA compra el terreno.\nAgnes: túnel C (~300 m)", "CDAA buys the land.\nAgnes: C Tunnel (~300 m)")),
         (2011, T("Muere Agnes (feb.)\ny otro buceador (oct.)", "Agnes dies (Feb)\nand another diver (Oct)")),
         (2018, T("Conexión con Green\nWaterhole · megafauna", "Link to Green\nWaterhole · megafauna")),
         (2025, T("Muere Gary Gibson\n(investigación abierta)", "Gary Gibson dies\n(open investigation)"))]
fig, ax = plt.subplots(figsize=(13, 3.6))
ax.axhline(0, color=DEEP, lw=2)
for k, (yr, txt) in enumerate(hitos):
    up = [1, -1, 1, -1, 1, 1, -1][k]
    c = ACC if yr in (2011, 2025) else DEEP
    ax.plot(yr, 0, "o", color=c, ms=8)
    ax.plot([yr, yr], [0, 0.55 * up], color=c, lw=0.8)
    ax.text(yr, 0.62 * up, f"{yr}\n{txt}" if up > 0 else f"{txt}\n{yr}", ha="center", va="bottom" if up > 0 else "top", fontsize=8, color=c)
ax.set_xlim(1981, 2028); ax.set_ylim(-1.8, 1.8); ax.axis("off")
ax.set_title(T("Tank Cave: cuarenta años de exploración", "Tank Cave: forty years of exploration"))
save(fig, "cronologia")
print("figuras en", OUT)
