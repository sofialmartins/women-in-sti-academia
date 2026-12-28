"""Figure G07: Professoren by sex: overall and STI.
Source: Destatis 2024, table 21341-12.
Reads aggregate CSV inputs; English chart labels; original calculations retained.
"""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

# Output folder relative to the project root.
output_dir = Path(__file__).resolve().parents[2] / "figures" / "germany"
output_dir.mkdir(parents=True, exist_ok=True)

# ==========================================
# 1. CONFIGURAÇÕES VISUAIS
# ==========================================

plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 12,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white"
})

cor_mulheres = "#8B0000"
cor_homens = "#808080"

# ==========================================
# 2. DADOS
# ==========================================

data_path = Path(__file__).resolve().parents[2] / "data/germany/aggregated/g07_professors_overall_and_sti_by_sex.csv"
data = pd.read_csv(data_path, encoding="utf-8")
categorias = data["scope"].map({"all_fields":"All professors", "selected_sti_fields":"STI professors"}).tolist()
mulheres_abs = data["female_count"].tolist()
homens_abs = data["male_count"].tolist()
totais = data["total"].tolist()

mulheres_pct = [m / t * 100 for m, t in zip(mulheres_abs, totais)]
homens_pct = [h / t * 100 for h, t in zip(homens_abs, totais)]

# ==========================================
# 3. FUNÇÕES AUXILIARES
# ==========================================

def inteiro_br(valor):
    return f"{valor:,}"

def percentual_br(valor):
    return f"{valor:.1f}%"

# ==========================================
# 4. FIGURA
# ==========================================

fig, ax = plt.subplots(figsize=(8.5, 2.8))

y_pos = [1, 0]
altura = 0.52

# Barras
ax.barh(y_pos, mulheres_pct, color=cor_mulheres, height=altura)
ax.barh(y_pos, homens_pct, left=mulheres_pct, color=cor_homens, height=altura)

# Rótulos internos das barras
for i in range(len(categorias)):
    # mulheres
    ax.text(
        mulheres_pct[i] / 2,
        y_pos[i],
        percentual_br(mulheres_pct[i]),
        ha="center",
        va="center",
        color="white",
        fontsize=12,
        fontweight="bold"
    )

    # homens
    ax.text(
        mulheres_pct[i] + homens_pct[i] / 2,
        y_pos[i],
        percentual_br(homens_pct[i]),
        ha="center",
        va="center",
        color="white",
        fontsize=12,
        fontweight="bold"
    )

    # totais à direita
    ax.text(
        102,
        y_pos[i],
        f"n = {inteiro_br(totais[i])}",
        ha="left",
        va="center",
        fontsize=11,
        color="#444444"
    )

# Eixos e rótulos
ax.set_yticks(y_pos)
ax.set_yticklabels(categorias)
ax.set_xlim(0, 112)
ax.set_xticks([])
ax.tick_params(axis='y', length=0)

for spine in ax.spines.values():
    spine.set_visible(False)

# Legenda
legenda = [
    Patch(facecolor=cor_mulheres, label="Women"),
    Patch(facecolor=cor_homens, label="Men")
]

ax.legend(
    handles=legenda,
    loc="lower center",
    bbox_to_anchor=(0.5, -0.45),
    ncol=2,
    frameon=False,
    fontsize=11
)

plt.tight_layout()

# Salvar
plt.savefig(
    output_dir / "g07_professors_overall_and_sti_by_sex.png",
    dpi=600,
    bbox_inches="tight",
    facecolor="white"
)

plt.close()
