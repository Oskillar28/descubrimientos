"""Ilustraciones propias del estudio de Boesmansgat (matplotlib).

Uso:  python3 scripts/figuras.py es figs
      python3 scripts/figuras.py en figs_en

Datos del README: §2 (medidas de la dolina y récords), §8 (cronología) y §9
(presión corregida por altitud y agua dulce, densidad del gas de Dave Shaw).
El corte NO está a escala horizontal: solo la profundidad es aproximada.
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


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. Corte de la dolina ----------
fig, ax = plt.subplots(figsize=(8.6, 8.2))
ax.set_xlim(-120, 260); ax.set_ylim(-300, 95)
ax.add_patch(Rectangle((-120, -300), 380, 395, fc=ROCK, ec="none"))
# dolina seca (80 m de pared hasta el agua)
ax.add_patch(Polygon([(-60, 80), (40, 80), (20, 0), (-35, 0)], closed=True, fc="white", ec=EDGE))
ax.add_patch(Rectangle((-120, 80), 380, 15, fc="#f3ead2", ec="none"))
ax.text(-115, 84, T("Borde de la dolina · ~1.500 m de altitud", "Sinkhole rim · ~1,500 m altitude"), fontsize=8.5, color=INK)
ax.annotate("", (-80, 0), (-80, 80), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
ax.text(-78, 40, T("~80 m de pared", "~80 m wall"), fontsize=8, color=INK, va="center")
# poza, grieta y sala
water = [(-35, 0), (20, 0), (10, -12), (6, -40), (60, -45), (200, -60), (230, -150), (220, -283), (-40, -283), (-70, -200), (-50, -90), (-8, -40), (-12, -12)]
ax.add_patch(Polygon(water, closed=True, fc=WATER, ec=EDGE, lw=1.1))
ax.add_patch(Rectangle((-40, -286), 260, 3, fc="#8c7a5a", ec="none"))
ax.text(90, -294, T("Fondo de limo · ~283 m", "Silt floor · ~283 m"), fontsize=8.5, ha="center", color=INK)
ax.text(18, -24, T("Grieta de entrada\n~1,5 × 3 m", "Entrance crack\n~1.5 × 3 m"), fontsize=8, color=INK)
ax.text(120, -125, T("SALA PRINCIPAL\n~1,2 km de perímetro", "MAIN CHAMBER\n~1.2 km perimeter"), fontsize=9, color=DEEP, ha="center", fontweight="bold")
# cabo de descenso
ax.plot([0, 0, 40], [0, -40, -270], color="#e6b800", lw=1, ls="--")
marks = [(-50, WARN, T("Deon se pierde en el ascenso · ~50 m (1994)", "Deon lost on the ascent · ~50 m (1994)")),
         (-220, DEEP, T("Don Shirley espera · 220 m (2005)", "Don Shirley waits · 220 m (2005)")),
         (-264, ACC, T("Dave Shaw muere · ~264 m (2005)", "Dave Shaw dies · ~264 m (2005)")),
         (-270, ACC, T("Cuerpo de Deon durante 10 años · ~270 m", "Deon's body for 10 years · ~270 m"))]
for y, c, t in marks:
    xx = 0 if y > -45 else 40 * (-y - 40) / 230
    ax.plot(xx, y, "o", color=c, ms=6)
    ty = {-264: -252, -270: -272}.get(y, y)
    ax.annotate(t, (xx, y), (62, ty), fontsize=8, color=c, va="center",
                bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5), arrowprops=dict(arrowstyle="-", color=c, lw=0.6))
ax.set_yticks([0, -50, -100, -150, -200, -250, -283]); ax.set_yticklabels(["0", "50", "100", "150", "200", "250", "283"])
ax.set_ylabel(T("Profundidad bajo la superficie del agua (m)", "Depth below the water surface (m)"))
ax.set_xticks([])
ax.set_title(T("Boesmansgat: corte esquemático (no a escala horizontal)", "Boesmansgat: schematic section (not to horizontal scale)"))
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
save(fig, "corte_boesmansgat")

# ---------- 2. Densidad del gas de Dave Shaw ----------
R = 0.08314; Tk = 291.15                      # 18 °C
d = np.linspace(0, 280, 281)
P = 0.85 + 0.098 * d                          # altitud + agua dulce (§9.1)
ppo2 = np.minimum(1.3, 0.21 * P)
inert = P - ppo2
fhe, fn2 = 82 / 96, 14 / 96                   # diluyente 82 % He, 14 % N2 (§9.2)
rho = (ppo2 * 32 + inert * (fhe * 4 + fn2 * 28)) / (R * Tk)
rho_air = P * 28.96 / (R * Tk)
fig, ax = plt.subplots(figsize=(8.6, 5))
ax.plot(d, rho, color=DEEP, lw=2.2, label=T("Gas de Dave Shaw (trimix, ppO₂ 1,3 bar)", "Dave Shaw's gas (trimix, ppO₂ 1.3 bar)"))
ax.plot(d[d <= 80], rho_air[d <= 80], color="#999", lw=1.4, ls=":", label=T("Aire (solo como referencia)", "Air (reference only)"))
ax.axhspan(5.2, 6.2, color=WARN, alpha=0.18)
ax.axhline(5.2, color=WARN, lw=1); ax.axhline(6.2, color=ACC, lw=1.2)
ax.text(4, 5.35, T("límite deseable 5,2 g/L", "preferred limit 5.2 g/L"), fontsize=8.5, color=WARN)
ax.text(4, 6.35, T("límite máximo 6,2 g/L (Anthony y Mitchell)", "maximum limit 6.2 g/L (Anthony & Mitchell)"), fontsize=8.5, color=ACC)
k = 264
ax.plot(k, rho[k], "o", color=ACC, ms=8)
ax.annotate(T(f"264 m: ~{rho[k]:.1f} g/L\n(≈1,6 veces el máximo)".replace(".", ","), f"264 m: ~{rho[k]:.1f} g/L\n(≈1.6 × the maximum)"),
            (k, rho[k]), (175, 9.6), fontsize=9, color=ACC, arrowprops=dict(arrowstyle="->", color=ACC))
cross = d[np.argmax(rho > 6.2)]
ax.axvline(cross, color=ACC, lw=0.6, ls="--")
ax.text(cross + 3, 1.0, T(f"supera el máximo\na partir de ~{cross:.0f} m", f"above the maximum\nfrom ~{cross:.0f} m"), fontsize=8, color=ACC)
ax.set_xlabel(T("Profundidad en Boesmansgat (m)", "Depth in Boesmansgat (m)")); ax.set_ylabel(T("Densidad del gas (g/L)", "Gas density (g/L)"))
ax.set_xlim(0, 280); ax.set_ylim(0, 11.5)
ax.set_title(T("Por qué no podía espirar: densidad del gas frente a profundidad", "Why he could not breathe out: gas density vs depth"))
ax.legend(loc="upper left", fontsize=8.5, frameon=False)
ax.text(0, -0.15, T("Cálculo propio a 18 °C con la presión corregida por altitud y agua dulce (§9.1).", "Own calculation at 18 °C with pressure corrected for altitude and fresh water (§9.1)."),
        transform=ax.transAxes, fontsize=8, color="#555", style="italic", va="top")
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "densidad_gas")
print(f"densidad a 264 m: {rho[264]:.2f} g/L · cruza 6,2 g/L a {cross:.0f} m")

# ---------- 3. Historia de los récords ----------
rec = [("1988", "Nuno Gomes", 123, DEEP), ("1993", "Sheck Exley", 263, DEEP), ("1994", "Nuno Gomes", 252, DEEP),
       ("1996", T("Nuno Gomes · récord mundial en cueva", "Nuno Gomes · cave world record"), 282.6, OK),
       ("2001", T("Verna van Schaik · récord femenino", "Verna van Schaik · women's record"), 186, "#7fa7c2"),
       ("2004", T("Verna van Schaik · récord femenino", "Verna van Schaik · women's record"), 221, "#7fa7c2"),
       ("2004", T("Dave Shaw · encuentra a Deon", "Dave Shaw · finds Deon"), 270, ACC),
       ("2022", T("Karen van den Oever · récord femenino", "Karen van den Oever · women's record"), 246.65, "#7fa7c2")]
fig, ax = plt.subplots(figsize=(9, 4.8))
y = np.arange(len(rec))
ax.barh(y, [r[2] for r in rec], color=[r[3] for r in rec], height=0.62)
for yi, (yr, who, dep, c) in zip(y, rec):
    ax.text(dep + 3, yi, f"{dep:g} m".replace(".", "," if LANG == "es" else "."), va="center", fontsize=8.5, color=INK)
ax.set_yticks(y); ax.set_yticklabels([f"{r[0]} · {r[1]}" for r in rec], fontsize=8.5); ax.invert_yaxis()
ax.axvline(283, color=EDGE, lw=1, ls="--"); ax.text(281, len(rec) - 0.4, T("fondo ~283 m", "floor ~283 m"), ha="right", fontsize=8, color=EDGE)
ax.set_xlim(0, 320); ax.set_xlabel(T("Profundidad alcanzada (m)", "Depth reached (m)"))
ax.set_title(T("Boesmansgat: las inmersiones récord documentadas (§2.2)", "Boesmansgat: documented record dives (§2.2)"))
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
save(fig, "records")
