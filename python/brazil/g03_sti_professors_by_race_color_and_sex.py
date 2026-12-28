"""Figure G03: STI professors by race/color and sex.
Source: Inep / SEDAP+, Higher Education Census 2023.
Reads aggregate CSV inputs; English chart labels; original calculations retained.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Output folder relative to the project root.
output_dir = Path(__file__).resolve().parents[2] / "figures" / "brazil"
output_dir.mkdir(parents=True, exist_ok=True)

# ==========================================
# 1. DEFINIÇÃO DA PASTA DE SALVAMENTO
# ==========================================

pasta_atual = output_dir

caminho_pdf = pasta_atual / 'g03_sti_professors_by_race_color_and_sex.pdf'
caminho_png = pasta_atual / 'g03_sti_professors_by_race_color_and_sex.png'

# ==========================================
# 2. DADOS ATUALIZADOS - 28 CINEs
# ==========================================

data_path = Path(__file__).resolve().parents[2] / "data/brazil/aggregated/g03_sti_professors_by_race_color_and_sex.csv"
data = pd.read_csv(data_path, encoding="utf-8")
df = data.rename(columns={"race_color": "Raca", "sex": "Sexo", "count": "QT_DOCENTES_CTI"})

total_geral = df['QT_DOCENTES_CTI'].sum()

df['Pct'] = (
    df['QT_DOCENTES_CTI'] / total_geral
) * 100

# Conferência dos totais
assert total_geral == 52432

assert df.loc[
    df['Sexo'] == 'Female',
    'QT_DOCENTES_CTI'
].sum() == 18029

assert df.loc[
    df['Sexo'] == 'Male',
    'QT_DOCENTES_CTI'
].sum() == 34403

# English number formatting
def formatar_numero(valor):
    return f'{valor:,.0f}'

def formatar_percentual(valor):
    return f'{valor:.1f}%'

# Valor de referência: mulheres brancas
mulheres_brancas = df[
    (df['Raca'] == 'White') &
    (df['Sexo'] == 'Female')
]['QT_DOCENTES_CTI'].values[0]

# Ordenar categorias de raça por volume total
ordem_raca = [
    'White',
    'Not declared',
    'Brown',
    'Black',
    'Yellow',
    'Indigenous'
]

df_pivot_val = df.pivot(
    index='Raca',
    columns='Sexo',
    values='QT_DOCENTES_CTI'
).reindex(ordem_raca)[::-1]

df_pivot_pct = df.pivot(
    index='Raca',
    columns='Sexo',
    values='Pct'
).reindex(ordem_raca)[::-1]

# ==========================================
# 3. CONFIGURAÇÕES VISUAIS
# ==========================================

plt.rcdefaults()

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = [
    'Times New Roman',
    'Times',
    'Liberation Serif',
    'DejaVu Serif'
]

plt.rcParams['pdf.fonttype'] = 42

# Dimensão física para página A4 no Word
fig, ax = plt.subplots(figsize=(5.9, 3.8), dpi=300)

y = np.arange(len(df_pivot_val))
height = 0.38

# Paleta original
cor_fem = '#A91D22'
cor_masc = '#BDC3C7'

# ==========================================
# 4. CONSTRUÇÃO DAS BARRAS
# ==========================================

ax.barh(
    y + height / 2,
    df_pivot_val['Female'],
    height,
    label='Women (Female)',
    color=cor_fem,
    edgecolor='#641013',
    linewidth=0.6,
    zorder=3
)

ax.barh(
    y - height / 2,
    df_pivot_val['Male'],
    height,
    label='Men (Male)',
    color=cor_masc,
    edgecolor='#7F8C8D',
    linewidth=0.6,
    zorder=3
)

# ==========================================
# 5. RÓTULOS DIRETOS NAS BARRAS
# ==========================================

for i, (idx, row) in enumerate(df_pivot_val.iterrows()):

    # Mulheres
    val_f = row['Female']
    pct_f = df_pivot_pct.loc[idx, 'Female']

    texto_f = (
        f'{formatar_numero(val_f)} '
        f'({formatar_percentual(pct_f)})'
    )

    ax.text(
        val_f + 350,
        y[i] + height / 2,
        texto_f,
        va='center',
        ha='left',
        fontsize=8.5,
        fontweight='bold',
        color='#7B1418',
        zorder=4,
        bbox=dict(
            boxstyle='square,pad=0.05',
            facecolor='white',
            edgecolor='none',
            alpha=0.8
        )
    )

    # Homens
    val_m = row['Male']
    pct_m = df_pivot_pct.loc[idx, 'Male']

    texto_m = (
        f'{formatar_numero(val_m)} '
        f'({formatar_percentual(pct_m)})'
    )

    ax.text(
        val_m + 350,
        y[i] - height / 2,
        texto_m,
        va='center',
        ha='left',
        fontsize=8,
        color='#34495E',
        zorder=4,
        bbox=dict(
            boxstyle='square,pad=0.05',
            facecolor='white',
            edgecolor='none',
            alpha=0.8
        )
    )

# ==========================================
# 6. LINHA DE REFERÊNCIA - MULHERES BRANCAS
# ==========================================

# Valor atualizado: 10.716
ax.axvline(
    mulheres_brancas,
    color='#A91D22',
    linestyle='--',
    linewidth=1.0,
    alpha=0.85,
    zorder=2
)

# ==========================================
# 7. CONFIGURAÇÃO DOS EIXOS E BORDAS
# ==========================================

ax.set_yticks(y)

ax.set_yticklabels(
    df_pivot_val.index,
    fontsize=9.5,
    fontweight='bold',
    color='#1C2833'
)

ax.set_xlim(0, 26500)
ax.xaxis.set_visible(False)

for spine in ['top', 'right', 'bottom']:
    ax.spines[spine].set_visible(False)

ax.spines['left'].set_color('#7F8C8D')
ax.spines['left'].set_linewidth(0.8)

# ==========================================
# 8. TÍTULO E SUBTÍTULO
# ==========================================

ax.text(
    0,
    1.13,
    'STI professors by race/color and sex',
    transform=ax.transAxes,
    fontsize=10.5,
    fontweight='bold',
    color='#17202A'
)

ax.text(
    0,
    1.06,
    f'Counts and share of the overall total '
    f'(N = {formatar_numero(total_geral)} professors)',
    transform=ax.transAxes,
    fontsize=8.5,
    color='#566573'
)

# ==========================================
# 9. LEGENDA
# ==========================================

ax.legend(
    loc='lower right',
    bbox_to_anchor=(0.99, 0.04),
    frameon=True,
    facecolor='white',
    edgecolor='#BDC3C7',
    fontsize=8.5
)

plt.tight_layout()

# ==========================================
# 10. SALVAMENTO AUTOMÁTICO EM PNG E PDF
# ==========================================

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

print(f'\nArquivos salvos com sucesso em:')
print(f'- {caminho_png}')
print(f'- {caminho_pdf}')
