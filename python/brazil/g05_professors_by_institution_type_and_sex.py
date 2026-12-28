"""Figure G05: Professors by institution type and sex: overall and STI.
Source: Inep / SEDAP+, Higher Education Census 2023.
Reads aggregate CSV inputs; English chart labels; original calculations retained.
"""
from pathlib import Path
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.patches import Patch

# Output folder relative to the project root.
output_dir = Path(__file__).resolve().parents[2] / "figures" / "brazil"
output_dir.mkdir(parents=True, exist_ok=True)

mpl.rcdefaults()
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "font.size": 11,
    "pdf.fonttype": 42,
})

data_path = Path(__file__).resolve().parents[2] / "data/brazil/aggregated/g05_professors_by_institution_type_and_sex.csv"
data = pd.read_csv(data_path, encoding="utf-8")
geral = data.loc[data["scope"] == "all_fields"].set_index("category")
cti = data.loc[data["scope"] == "selected_sti_fields"].set_index("category").reindex(geral.index)
categorias = [label.replace("University centers", "University\ncenters").replace("Federal Institutes", "Federal\nInstitutes") for label in geral.index] + ["Overall total"]
f_geral = geral["female_count"].to_numpy(dtype=int)
m_geral = geral["male_count"].to_numpy(dtype=int)
f_cti = cti["female_count"].to_numpy(dtype=int)
m_cti = cti["male_count"].to_numpy(dtype=int)

def adicionar_total(v):
    return np.append(v, v.sum())

f_geral, m_geral, f_cti, m_cti = [
    adicionar_total(v) for v in (f_geral, m_geral, f_cti, m_cti)
]
t_geral = f_geral + m_geral
t_cti = f_cti + m_cti

assert t_geral[-1] == 356741 and t_cti[-1] == 97703

def fmt_n(v):
    return f"{v:,.0f}"

def fmt_pct(v):
    return f"{v:.1f}%"

# Amarelo para todas as áreas e azul para CT&I;
# tons mais escuros para mulheres, mais claros para homens.
cores = {
    "All fields": ("#D3A11C", "#F3DF96", "#222222", "#222222"),
    "STI": ("#295B86", "#B5D1E9", "#FFFFFF", "#222222"),
}

fig, ax = plt.subplots(figsize=(10.6, 7.1), facecolor="white")
fig.subplots_adjust(left=0.235, right=0.94, top=0.86, bottom=0.145)

# Todas as barras compartilham a mesma escala.
centros = np.arange(len(categorias)) * 1.62
centros[-1] += 0.20
deslocamento = 0.32
altura = 0.54

for i, centro in enumerate(centros):
    for nome, pos, f, m in [
        ("All fields", centro-deslocamento, f_geral[i], m_geral[i]),
        ("STI", centro+deslocamento, f_cti[i], m_cti[i]),
    ]:
        total = f + m
        pct_f = f / total * 100
        pct_m = m / total * 100
        cor_f, cor_m, texto_f, texto_m = cores[nome]
        ax.barh(pos, pct_f, height=altura, color=cor_f, zorder=2)
        ax.barh(pos, pct_m, left=pct_f, height=altura, color=cor_m, zorder=2)
        ax.text(-2.4, pos, nome, va="center", ha="right",
                color="#333333", fontsize=10.8)
        ax.text(pct_f/2, pos, f"{fmt_n(f)} ({fmt_pct(pct_f)})",
                ha="center", va="center", fontsize=11,
                fontweight="bold", color=texto_f)
        ax.text(pct_f+pct_m/2, pos, f"{fmt_n(m)} ({fmt_pct(pct_m)})",
                ha="center", va="center", fontsize=11,
                fontweight="bold", color=texto_m)
        ax.text(113, pos, fmt_n(total), ha="center", va="center",
                fontsize=11, fontweight="bold" if i == len(categorias)-1 else "normal",
                color="#222222")
    if i < len(categorias)-1:
        divisor = (centro + centros[i+1])/2
        ax.hlines(divisor, -40, 125,
                  color="#B5B5B5" if i == len(categorias)-2 else "#E2E2E2",
                  linewidth=0.9 if i == len(categorias)-2 else 0.6,
                  clip_on=False, zorder=0)

ax.set_ylim(centros[-1]+0.75, centros[0]-0.72)
ax.set_xlim(0, 126)
ax.set_xticks([])
ax.set_yticks(centros, categorias)
ax.tick_params(axis="y", length=0, pad=52, labelsize=11.6)
ax.get_yticklabels()[-1].set_fontweight("bold")
for s in ax.spines.values():
    s.set_visible(False)

ax.text(50, 1.032, "Distribution by sex", transform=ax.get_xaxis_transform(),
        fontsize=11.7, fontweight="bold", ha="center", va="bottom")
ax.text(113, 1.032, "Total\nprofessors", transform=ax.get_xaxis_transform(),
        fontsize=11, fontweight="bold", ha="center", va="bottom")

fig.legend(
    handles=[
        Patch(color=cores["All fields"][0], label="All fields - Women"),
        Patch(color=cores["All fields"][1], label="All fields - Men"),
        Patch(color=cores["STI"][0], label="STI - Women"),
        Patch(color=cores["STI"][1], label="STI - Men"),
    ],
    loc="upper center", bbox_to_anchor=(0.54, 0.985),
    ncol=4, frameon=False, fontsize=11.2, columnspacing=1.4, handlelength=1.6
)

fig.text(0.07, 0.089,
         "Note: All fields include active professors linked to courses with a non-empty CINE Brasil code.\n"
         "STI denotes the research-defined selection of fields. Percentages show the shares of women and men\n"
         "in each population (all fields or STI), by institution type.",
         ha="left", va="top", fontsize=9.5, color="#444444", linespacing=1.2)
fig.text(0.07, 0.015,
         "Source: Own calculations from the 2023 Higher Education Census microdata (Inep/SEDAP+).",
         ha="left", fontsize=9.5, color="#444444")

pasta = output_dir
png = pasta / "g05_professors_by_institution_type_and_sex.png"
pdf = pasta / "g05_professors_by_institution_type_and_sex.pdf"
fig.savefig(png, dpi=600, bbox_inches="tight", pad_inches=0.16, facecolor="white")
fig.savefig(pdf, bbox_inches="tight", pad_inches=0.16, facecolor="white")
plt.close(fig)
print(f"Arquivos salvos em:\n{png}\n{pdf}")
