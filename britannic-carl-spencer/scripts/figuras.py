"""Ilustraciones propias del estudio del Britannic y Carl Spencer (matplotlib).

Uso:  python3 scripts/figuras.py es figs
      python3 scripts/figuras.py en figs_en

Datos del README: §1 y §4 (pecio a ~120 m, casco hasta ~90 m), §5 (expediciones),
§8–9 (bailout a ~91 m, convulsión a ~37 m, ppO2 del nitrox 50). Agua de mar:
P ≈ 1,013 + 0,1006 × profundidad. El corte NO está a escala horizontal.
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
num = (lambda v, d=2: f"{v:.{d}f}".replace(".", ",") if LANG == "es" else f"{v:.{d}f}")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 12})
SEA = "#cfe6f2"; SAND = "#e3d5b3"; INK = "#1f2d3a"; DEEP = "#0b3d5c"; ACC = "#d64545"; WARN = "#f08a24"; OK = "#2f8f5b"; HULL = "#3b3b3b"
P = lambda d: 1.013 + 0.10055 * d


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------- 1. El pecio y las profundidades de la inmersión de 2009 ----------
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.set_xlim(-20, 300); ax.set_ylim(-130, 8)
ax.add_patch(Rectangle((-20, -130), 320, 138, fc=SEA, ec="none"))
ax.add_patch(Rectangle((-20, -130), 320, 10, fc=SAND, ec="none"))
ax.plot([-20, 300], [0, 0], color=DEEP, lw=1.2)
# casco tumbado (269 m de eslora, ~28 m de manga) con la proa doblada
hull = [(20, -120), (245, -120), (262, -118), (270, -112), (262, -98), (240, -92), (30, -92), (22, -100)]
ax.add_patch(Polygon(hull, closed=True, fc=HULL, ec="black", lw=0.8))
ax.text(140, -106, T("HMHS Britannic · 269 m de eslora, tumbado sobre estribor", "HMHS Britannic · 269 m long, lying on her starboard side"),
        color="white", ha="center", va="center", fontsize=9)
ax.text(268, -88, T("proa doblada\ncontra el fondo", "bow bent\non the seabed"), fontsize=7.5, ha="center", color=INK)
ax.axhline(-90, color=WARN, lw=0.8, ls="--"); ax.text(-17, -88.5, T("parte más alta del casco ~90 m", "highest point of the hull ~90 m"), fontsize=8, color=WARN)
ax.text(-17, -127.5, T("fondo ~119–122 m", "seabed ~119–122 m"), fontsize=8, color="#6b5a33")
# línea de ascenso de Spencer (esquema)
ax.plot([150, 150], [-91, -3], color=ACC, lw=1, ls=":")
ax.plot(150, -91, "o", color=WARN, ms=7)
ax.annotate(T("Problema y bailout a ~91 m", "Problem and bailout at ~91 m"), (150, -91), (165, -78), fontsize=8.5, color=WARN,
            arrowprops=dict(arrowstyle="-", color=WARN, lw=0.6))
ax.plot(150, -36.6, "o", color=ACC, ms=8)
ax.annotate(T("Convulsión hacia los 37 m (120 pies):\nbotella «aire» con ~50 % de O₂ → ppO₂ ≈ 2,35 bar",
              "Seizure at about 37 m (120 ft):\n'air' cylinder holding ~50 % O₂ → ppO₂ ≈ 2.35 bar"),
            (150, -36.6), (165, -40), fontsize=8.5, color=ACC, arrowprops=dict(arrowstyle="-", color=ACC, lw=0.6))
ax.axhspan(-22, 0, color=OK, alpha=0.08)
ax.text(165, -12, T("Profundidad máxima segura del nitrox 50: ~18–22 m", "Maximum safe depth for nitrox 50: ~18–22 m"), fontsize=8.5, color=OK)
ax.set_yticks([0, -20, -40, -60, -80, -100, -120]); ax.set_yticklabels(["0", "20", "40", "60", "80", "100", "120"])
ax.set_ylabel(T("Profundidad (m)", "Depth (m)")); ax.set_xticks([])
ax.set_title(T("El pecio del Britannic y la última inmersión de Carl Spencer (esquema)", "The Britannic wreck and Carl Spencer's last dive (schematic)"))
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
save(fig, "pecio_profundidades")

# ---------- 2. ppO2 del aire y del nitrox 50 ----------
d = np.linspace(0, 45, 451)
fig, ax = plt.subplots(figsize=(8.6, 4.8))
ax.plot(d, 0.21 * P(d), color=DEEP, lw=2, label=T("Aire (21 % O₂): lo que decía la etiqueta", "Air (21 % O₂): what the label said"))
ax.plot(d, 0.50 * P(d), color=ACC, lw=2, label=T("Nitrox 50 (50 % O₂): lo que había dentro", "Nitrox 50 (50 % O₂): what was inside"))
ax.axhline(1.4, color=WARN, lw=1, ls="--"); ax.axhline(1.6, color=ACC, lw=1, ls="--")
ax.text(0.5, 1.43, T("1,4 bar · límite de trabajo", "1.4 bar · working limit"), fontsize=8, color=WARN)
ax.text(0.5, 1.63, T("1,6 bar · límite de descompresión", "1.6 bar · decompression limit"), fontsize=8, color=ACC)
for lim in (1.4, 1.6):
    mod = (lim / 0.5 - 1.013) / 0.10055
    ax.plot(mod, lim, "s", color=ACC, ms=5)
ax.plot(36.6, 0.5 * P(36.6), "o", color=ACC, ms=9)
ax.annotate(T(f"36,6 m: {num(0.5 * P(36.6))} bar\n(≈1,5 veces el máximo)", f"36.6 m: {num(0.5 * P(36.6))} bar\n(≈1.5 × the maximum)"),
            (36.6, 0.5 * P(36.6)), (24, 2.55), fontsize=9, color=ACC, arrowprops=dict(arrowstyle="->", color=ACC))
ax.plot(36.6, 0.21 * P(36.6), "o", color=DEEP, ms=7)
ax.annotate(T(f"con aire: {num(0.21 * P(36.6))} bar ✓", f"with air: {num(0.21 * P(36.6))} bar ✓"), (36.6, 0.21 * P(36.6)), (33, 0.72), fontsize=8.5, color=DEEP)
ax.set_xlabel(T("Profundidad (m)", "Depth (m)")); ax.set_ylabel(T("Presión parcial de oxígeno (bar)", "Oxygen partial pressure (bar)"))
ax.set_xlim(0, 45); ax.set_ylim(0, 2.9)
ax.set_title(T("La botella mal etiquetada: oxígeno respirado según la profundidad", "The mislabelled cylinder: oxygen breathed vs depth"))
ax.legend(loc="upper left", fontsize=8.5, frameon=False, bbox_to_anchor=(0, 0.93))
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "ppo2_nitrox50")

# ---------- 3. Cronología de las expediciones (§5) ----------
ev = [(1916, T("Hundimiento\n(30 muertos)", "Sinking\n(30 dead)"), ACC), (1975, T("Cousteau\nlo localiza", "Cousteau\nlocates it"), DEEP),
      (1995, T("Ballard\n(NR-1)", "Ballard\n(NR-1)"), DEEP), (1997, T("Gurr: primer\nbuceo técnico", "Gurr: first\ntech diving"), DEEP),
      (1999, T("GUE\npenetración", "GUE\npenetration"), DEEP), (2003, T("Spencer: todo\nen rebreather", "Spencer: all\non rebreathers"), DEEP),
      (2006, T("Chatterton\ny Kohler", "Chatterton\nand Kohler"), DEEP), (2009, T("Muere\nCarl Spencer", "Carl Spencer\ndies"), ACC),
      (2015, T("Primera\ncampana", "First\nbell"), DEEP), (2016, T("Centenario\n(BBC)", "Centenary\n(BBC)"), DEEP),
      (2019, T("Muere\nTim Saville", "Tim Saville\ndies"), ACC), (2025, T("Primeros objetos\nrecuperados", "First objects\nrecovered"), OK)]
fig, ax = plt.subplots(figsize=(13, 3.8))
ax.axhline(0, color=DEEP, lw=2)
for k, (yr, txt, c) in enumerate(ev):
    x = k                      # separación uniforme: el orden importa más que la escala
    up = 1 if k % 2 == 0 else -1
    ax.plot(x, 0, "o", color=c, ms=8)
    ax.plot([x, x], [0, 0.5 * up], color=c, lw=0.8)
    ax.text(x, 0.58 * up, f"{yr}\n{txt}" if up > 0 else f"{txt}\n{yr}", ha="center", va="bottom" if up > 0 else "top", fontsize=8.5, color=c)
ax.text(0.5, 0.12, "··· 59 " + T("años", "years") + " ···", fontsize=8, color=DEEP, ha="center")
ax.set_xlim(-0.7, len(ev) - 0.3); ax.set_ylim(-1.9, 1.9); ax.axis("off")
ax.set_title(T("Britannic: del hundimiento a las expediciones (1916–2025, sin escala de tiempo)", "Britannic: from the sinking to the expeditions (1916–2025, not to time scale)"))
save(fig, "cronologia_expediciones")
