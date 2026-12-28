"""Figure G01: STI professors by university sector.
Source: Inep / SEDAP+, Higher Education Census 2023.
Reads aggregate CSV inputs; English chart labels; original calculations retained.
"""
from pathlib import Path
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Output folder relative to the project root.
output_dir = Path(__file__).resolve().parents[2] / "figures" / "brazil"
output_dir.mkdir(parents=True, exist_ok=True)

# 0. Reseta configurações e define Times New Roman globalmente
mpl.rcdefaults()
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman", "Liberation Serif", "DejaVu Serif"]

# 1. Dados atualizados
data_path = Path(__file__).resolve().parents[2] / "data/brazil/aggregated/g01_sti_professors_by_sector.csv"
data = pd.read_csv(data_path, encoding="utf-8")
mulheres_n = data["female_count"].to_numpy(dtype=int)
homens_n = data["male_count"].to_numpy(dtype=int)
totais = mulheres_n + homens_n
overall = int(data.loc[data["is_total"] == 1, ["female_count", "male_count"]].sum(axis=1).iloc[0])
categorias = [
    f"{label}\n(N = {total:,})" if is_total else f"{label}\n(n = {total:,} | {total / overall:.0%})"
    for label, total, is_total in zip(data["category"], totais, data["is_total"])
]

mulheres_pct = (mulheres_n / totais) * 100
homens_pct = (homens_n / totais) * 100


def fmt_br(num):
    return f"{num:,}"


# 2. Configuração da figura
fig, ax = plt.subplots(figsize=(10, 4.8), dpi=300)

cor_mulheres = "#B22222"  # Vermelho (Firebrick / Carmesim elegante para publicação)
cor_homens = "#7F8C8D"    # Cinza neutro com bom contraste para texto branco

y = np.arange(len(categorias))
altura = 0.52

# 3. Barras empilhadas 100%
ax.barh(y, mulheres_pct, height=altura, color=cor_mulheres, label="Women")
ax.barh(
    y,
    homens_pct,
    left=mulheres_pct,
    height=altura,
    color=cor_homens,
    label="Men",
)

# 4. Rótulos compostos dentro das barras
for i in range(len(categorias)):
    # Rótulo Mulheres
    ax.text(
        mulheres_pct[i] / 2,
        y[i],
        f"{mulheres_pct[i]:.0f}% ({fmt_br(mulheres_n[i])})",
        va="center",
        ha="center",
        color="white",
        fontweight="bold",
        fontsize=10.5,
    )
    # Rótulo Homens
    ax.text(
        mulheres_pct[i] + (homens_pct[i] / 2),
        y[i],
        f"{homens_pct[i]:.0f}% ({fmt_br(homens_n[i])})",
        va="center",
        ha="center",
        color="white",
        fontweight="bold",
        fontsize=10.5,
    )

# 5. Linha de paridade (50%)
ax.axvline(50, color="#222222", linestyle="--", linewidth=1, alpha=0.8, zorder=3)
ax.text(
    51,
    len(categorias) - 0.58,
    "Parity (50%)",
    fontsize=9.5,
    color="#222222",
    va="bottom",
)

# 6. Eixos, título e legenda
ax.set_yticks(y)
ax.set_yticklabels(categorias, fontsize=11, color="#111111")
ax.set_xlim(0, 100)
ax.set_ylim(-0.5, len(categorias) - 0.35)
ax.tick_params(axis="x", labelsize=10.5, colors="#111111")
ax.tick_params(axis="y", length=0, pad=8)
ax.set_xlabel(
    "Share of professors (%)", fontsize=11, color="#111111", labelpad=8
)

fig.suptitle(
    "Women account for about one-third of STI professors\nin both public and private sectors",
    x=0.22,
    y=0.97,
    ha="left",
    fontsize=13,
    fontweight="bold",
    color="#111111",
)

ax.legend(
    loc="lower left",
    bbox_to_anchor=(0.0, 1.03),
    ncol=2,
    frameon=False,
    fontsize=11,
)

# Remove bordas superiores e direitas
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#CCCCCC")
ax.spines["bottom"].set_color("#CCCCCC")

# Ajuste manual de margens
plt.subplots_adjust(left=0.22, right=0.97, top=0.76, bottom=0.14)

# 7. Salvar na pasta de figuras
pasta_script = output_dir
caminho_png = os.path.join(pasta_script, "g01_sti_professors_by_sector.png")
caminho_pdf = os.path.join(pasta_script, "g01_sti_professors_by_sector.pdf")

plt.savefig(caminho_png, dpi=300, bbox_inches="tight")
plt.savefig(caminho_pdf, bbox_inches="tight")
plt.close(fig)

print(f"\nArquivos salvos com sucesso em:\n- {caminho_png}\n- {caminho_pdf}\n")
