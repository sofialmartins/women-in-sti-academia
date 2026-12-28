"""Figure G02: STI professors by broad CINE field and sex.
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

plt.rcParams.update({
    'font.family': 'Times New Roman',
    'font.size': 12
})

cor_mulheres = '#B22222'
cor_homens = '#859395'

# ==========================================
# 2. DADOS ATUALIZADOS - 28 CINEs
# ==========================================

data_path = Path(__file__).resolve().parents[2] / "data/brazil/aggregated/g02_sti_professors_by_cine_field_and_sex.csv"
data = pd.read_csv(data_path, encoding="utf-8")
areas = data["category"].replace({
    "Natural sciences, mathematics and statistics": "Natural sciences,\nmathematics and statistics",
    "Engineering, manufacturing and construction": "Engineering, manufacturing\nand construction",
}).tolist()
mulheres = data["female_count"].to_numpy(dtype=int)
homens = data["male_count"].to_numpy(dtype=int)

totais = mulheres + homens

# Cálculo dos percentuais
pct_mulheres = mulheres / totais * 100
pct_homens = homens / totais * 100

# English number formatting
def formatar_numero(valor):
    return f'{valor:,.0f}'

def formatar_percentual(valor):
    return f'{valor:.1f}%'

# Rótulos das áreas com valores totais
rotulos = [
    f'{area}\n(N = {formatar_numero(total)})'
    for area, total in zip(areas, totais)
]

# ==========================================
# 3. CONSTRUÇÃO DO GRÁFICO
# ==========================================

fig, ax = plt.subplots(figsize=(11, 5))

y = np.arange(len(areas))

ax.barh(
    y,
    pct_mulheres,
    height=0.55,
    color=cor_mulheres,
    label='Women'
)

ax.barh(
    y,
    pct_homens,
    left=pct_mulheres,
    height=0.55,
    color=cor_homens,
    label='Men'
)

# ==========================================
# 4. RÓTULOS INTERNOS
# ==========================================

for i in range(len(areas)):

    texto_mulheres = (
        f'{formatar_percentual(pct_mulheres[i])}'
        f' ({formatar_numero(mulheres[i])})'
    )

    texto_homens = (
        f'{formatar_percentual(pct_homens[i])}'
        f' ({formatar_numero(homens[i])})'
    )

    ax.text(
        pct_mulheres[i] / 2,
        y[i],
        texto_mulheres,
        ha='center',
        va='center',
        color='white',
        fontsize=11,
        fontweight='bold'
    )

    ax.text(
        pct_mulheres[i] + pct_homens[i] / 2,
        y[i],
        texto_homens,
        ha='center',
        va='center',
        color='white',
        fontsize=11,
        fontweight='bold'
    )

# ==========================================
# 5. LINHA DE PARIDADE
# ==========================================

ax.axvline(
    50,
    color='#444444',
    linestyle='--',
    linewidth=1,
    alpha=0.8
)

ax.text(
    51,
    1.02,
    'Parity (50%)',
    transform=ax.get_xaxis_transform(),
    fontsize=10,
    color='#444444',
    ha='left',
    va='bottom'
)

# ==========================================
# 6. CONFIGURAÇÃO DOS EIXOS
# ==========================================

ax.set_yticks(y)
ax.set_yticklabels(rotulos)

ax.invert_yaxis()

ax.set_xlim(0, 100)
ax.set_xticks(np.arange(0, 101, 20))

ax.set_xlabel(
    'Share of professors (%)',
    fontsize=12
)

ax.tick_params(axis='y', length=0)

# Remoção das bordas desnecessárias
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)

# ==========================================
# 7. LEGENDA
# ==========================================

ax.legend(
    loc='lower left',
    bbox_to_anchor=(0, 1.08),
    ncol=2,
    frameon=False,
    fontsize=12
)

# Ajuste das margens
plt.tight_layout()

# ==========================================
# 8. SALVAMENTO AUTOMÁTICO EM PNG E PDF
# ==========================================

pasta_script = output_dir

caminho_png = pasta_script / 'g02_sti_professors_by_cine_field_and_sex.png'
caminho_pdf = pasta_script / 'g02_sti_professors_by_cine_field_and_sex.pdf'

# Salvar PNG em alta resolução
fig.savefig(
    caminho_png,
    dpi=600,
    bbox_inches='tight',
    facecolor='white'
)

# Salvar PDF vetorial
fig.savefig(
    caminho_pdf,
    format='pdf',
    bbox_inches='tight',
    facecolor='white'
)

plt.close(fig)

# Confirmar salvamento
print(f'\nArquivos salvos com sucesso em:')
print(f'- {caminho_png}')
print(f'- {caminho_pdf}')
