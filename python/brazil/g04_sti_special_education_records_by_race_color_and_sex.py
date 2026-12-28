"""Figure G04: STI professors with positive special-education records, by race/color and sex.
Source: Inep / SEDAP+, Higher Education Census 2023.
Reads aggregate CSV inputs; English chart labels; original calculations retained.
"""
import os
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from pathlib import Path

# Output folder relative to the project root.
output_dir = Path(__file__).resolve().parents[2] / "figures" / "brazil"
output_dir.mkdir(parents=True, exist_ok=True)

# ==========================================
# 1. CONFIGURAÇÕES VISUAIS
# ==========================================

plt.rcdefaults()

plt.rcParams.update({
    'font.family': 'Times New Roman',
    'font.size': 12,
    'pdf.fonttype': 42
})

cor_mulheres = '#B22222'
cor_homens = '#808080'

# ==========================================
# 2. DADOS ATUALIZADOS - 28 CINEs
# ==========================================

data_path = Path(__file__).resolve().parents[2] / "data/brazil/aggregated/g04_sti_special_education_records_by_race_color_and_sex.csv"
data = pd.read_csv(data_path, encoding="utf-8")
categorias = data["race_color"].replace({"Not declared": "Not\ndeclared"}).tolist()
# Missing, not-returned counts remain NaN; do not impute them.
mulheres = data["female_count"].to_numpy(dtype=float)
homens = data["male_count"].to_numpy(dtype=float)
assert data.loc[data["female_status"] == "not_returned", "female_count"].isna().all()

# Conferência dos registros retornados
total_mulheres = int(np.nansum(mulheres))
total_homens = int(np.nansum(homens))
total_raca = total_mulheres + total_homens

# Total de registros positivos da consulta 25
total_referencia = int(data["reference_total"].iloc[0])

# Conferência dos totais
assert total_mulheres == 88
assert total_homens == 146
assert total_raca == 234

# ==========================================
# 3. CONSTRUÇÃO DO GRÁFICO
# ==========================================

x = np.arange(len(categorias))
largura = 0.35

fig, ax = plt.subplots(figsize=(10, 5.5))

# Barras das mulheres
barras_mulheres = ax.bar(
    x - largura / 2,
    mulheres,
    largura,
    label='Women',
    color=cor_mulheres
)

# Barras dos homens
barras_homens = ax.bar(
    x + largura / 2,
    homens,
    largura,
    label='Men',
    color=cor_homens
)

# ==========================================
# 4. RÓTULOS DOS VALORES ABSOLUTOS
# ==========================================

# Mulheres: valores retornados e indicação NR
for i, valor in enumerate(mulheres):

    if np.isnan(valor):
        ax.text(
            x[i] - largura / 2,
            1.5,
            'NR',
            ha='center',
            va='bottom',
            fontsize=10,
            color=cor_mulheres
        )

    else:
        ax.text(
            x[i] - largura / 2,
            valor + 1.5,
            f'{int(valor)}',
            ha='center',
            va='bottom',
            fontsize=11
        )

# Homens: valores absolutos
ax.bar_label(
    barras_homens,
    padding=4,
    fontsize=11
)

# ==========================================
# 5. CONFIGURAÇÃO DOS EIXOS
# ==========================================

ax.set_ylabel(
    'Number of professors',
    fontsize=12
)

ax.set_xticks(x)
ax.set_xticklabels(categorias, fontsize=12)

ax.set_ylim(0, 110)
ax.set_yticks(np.arange(0, 101, 20))

# Linhas de referência discretas
ax.set_axisbelow(True)

ax.grid(
    axis='y',
    linestyle='--',
    linewidth=0.5,
    alpha=0.4
)

# Remoção das bordas desnecessárias
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# ==========================================
# 6. LEGENDA
# ==========================================

ax.legend(
    loc='upper right',
    frameon=False,
    ncol=2,
    fontsize=12
)

# ==========================================
# 7. NOTA METODOLÓGICA
# ==========================================

fig.text(
    0.10,
    0.025,
    f'Note: The race/color cross-tabulation returned '
    f'{total_raca} of {total_referencia} positive records.\n'
    'NR = count not returned by the query; '
    'not necessarily zero.',
    ha='left',
    fontsize=10,
    style='italic'
)

# Ajuste das margens
plt.tight_layout(rect=[0, 0.12, 1, 1])

# ==========================================
# 8. SALVAMENTO AUTOMÁTICO EM PNG E PDF
# ==========================================

pasta_script = output_dir

caminho_png = pasta_script / 'g04_sti_special_education_records_by_race_color_and_sex.png'
caminho_pdf = pasta_script / 'g04_sti_special_education_records_by_race_color_and_sex.pdf'

# PNG em alta resolução
fig.savefig(
    caminho_png,
    format='png',
    dpi=600,
    bbox_inches='tight',
    facecolor='white'
)

# PDF vetorial
fig.savefig(
    caminho_pdf,
    format='pdf',
    bbox_inches='tight',
    facecolor='white'
)

plt.close(fig)

# Confirmar salvamento
print('\nArquivos salvos com sucesso em:')
print(f'- {caminho_png}')
print(f'- {caminho_pdf}')
