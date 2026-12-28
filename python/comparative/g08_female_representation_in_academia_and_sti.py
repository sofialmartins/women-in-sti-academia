"""Figure G08: Female representation in academia and STI: Brazil and Germany.
Source: Inep / SEDAP+, Higher Education Census 2023; Destatis 2024, table 21341-12.
Reads aggregate CSV inputs; English chart labels; original calculations retained.
"""
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager
from matplotlib.patches import Patch
from pathlib import Path

# Output folder relative to the project root.
output_dir = Path(__file__).resolve().parents[2] / "figures" / "comparative"
output_dir.mkdir(parents=True, exist_ok=True)

fontes = {f.name for f in font_manager.fontManager.ttflist}
fonte = next((f for f in ["Times New Roman", "Liberation Serif", "DejaVu Serif"] if f in fontes), "serif")
plt.rcParams.update({"font.family": fonte, "font.size": 11,
                     "axes.unicode_minus": False})

data_path = Path(__file__).resolve().parents[2] / "data/comparative/g08_female_representation_in_academia_and_sti.csv"
data = pd.read_csv(data_path, encoding="utf-8")
dados = {
    country: list(zip(part["female_count"], part["total"]))
    for country, part in data.groupby("country", sort=False)
}
cores = ["#D5AE44", "#35628C"]

def num(n):
    return f"{n:,}"

def pct(p, casas=1):
    return f"{p:.{casas}f}"

fig, ax = plt.subplots(figsize=(8.6, 3.25))
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

for (pais, pares), centro in zip(dados.items(), [2.4, 0.65]):
    percentuais = [100*m/n for m,n in pares]
    for (m,n), p, y, cor in zip(pares, percentuais, [centro+0.34, centro-0.34], cores):
        ax.barh(y, p, height=0.53, color=cor, zorder=3)
        ax.text(p+0.9, y, f"{pct(p)}%   ({num(m)} of {num(n)})",
                va="center", ha="left", fontsize=10.8, color="#222222")
    ax.text(-2.2, centro, pais, ha="right", va="center",
            fontweight="bold", fontsize=12, clip_on=False)
    delta = percentuais[1] - percentuais[0]
    ax.text(77.4, centro, f"−{pct(abs(delta))} pp", ha="center", va="center",
            fontsize=12, fontweight="bold", color="#333333")

ax.text(77.4, 3.28, "Difference", ha="center", va="center", fontsize=10)
ax.set_xlim(0, 85)
ax.set_ylim(-0.1, 3.48)
ax.set_yticks([])
ax.set_xticks(range(0, 51, 10))
ax.set_xticklabels([f"{x}%" for x in range(0, 51, 10)])
ax.tick_params(axis="x", length=0, pad=6)
for x in range(0, 51, 10):
    ax.vlines(x, 0.02, 3.0, color="#E6E6E6", linewidth=0.65, zorder=0)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.axhline(1.53, color="#DADADA", linewidth=0.7, zorder=0)

fig.legend(handles=[Patch(facecolor=cores[0], label="All fields"),
                    Patch(facecolor=cores[1], label="STI")],
           loc="lower center", bbox_to_anchor=(0.5, 0.015),
           ncol=2, frameon=False, handlelength=1.5, columnspacing=2.5)
fig.subplots_adjust(left=0.15, right=0.99, top=0.95, bottom=0.20)

fig.savefig(output_dir / "g08_female_representation_in_academia_and_sti.png", dpi=600,
            bbox_inches="tight", facecolor="white")
plt.close()
