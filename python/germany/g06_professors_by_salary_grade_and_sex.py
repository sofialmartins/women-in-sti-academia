"""Figure G06: Professoren by salary grade and sex.
Source: Destatis 2024, table 21341-05.
Reads aggregate CSV inputs; English chart labels; original calculations retained.
"""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch
from matplotlib import font_manager

# Output folder relative to the project root.
output_dir = Path(__file__).resolve().parents[2] / "figures" / "germany"
output_dir.mkdir(parents=True, exist_ok=True)

# Fonte alternativa apenas quando Times New Roman não estiver instalada.
fontes = {f.name for f in font_manager.fontManager.ttflist}
fonte = 'Times New Roman' if 'Times New Roman' in fontes else 'Liberation Serif'
plt.rcParams.update({'font.family': fonte, 'font.size': 11,
                     'figure.facecolor': 'white', 'savefig.facecolor': 'white'})
vermelho, cinza = '#8B0000', '#808080'
data_path = Path(__file__).resolve().parents[2] / "data/germany/aggregated/g06_professors_by_salary_grade_and_sex.csv"
data = pd.read_csv(data_path, encoding="utf-8")
grupos = [
    (group, list(zip(part["category"], part["female_count"], part["male_count"])))
    for group, part in data.groupby("salary_group", sort=False)
]
assert sum(w for _, rows in grupos[1:] for _, w, m in rows) == 7643
assert sum(m for _, rows in grupos[1:] for _, w, m in rows) == 18682

def num(v): return f'{v:,}'
def pct(v): return f'{v:.1f}%'

# Um único eixo; altura física suficiente para os textos.
fig, ax = plt.subplots(figsize=(10, 8.8))
fig.subplots_adjust(left=.055, right=.965, top=.97, bottom=.09)
ax.set_xlim(-44, 100)
ax.axis('off')
y = 0
for i, (titulo, linhas) in enumerate(grupos):
    if i:
        ax.hlines(y-.25, -44, 100, color='#D9D9D9', lw=.65)
        y += .20
    ax.text(-44, y, titulo, fontsize=12, weight='bold', va='center', color='#303030')
    y += .90
    for nome, mulheres, homens in linhas:
        total = mulheres + homens
        p = 100 * mulheres / total
        ax.barh(y, p, height=.78, color=vermelho)
        ax.barh(y, 100-p, left=p, height=.78, color=cinza)
        # Rótulo e total na mesma linha, em duas colunas distintas.
        ax.text(-43, y, nome, ha='left', va='center', fontsize=11,
                fontstyle='italic' if nome in ('Junior professors', 'Visiting professors') else 'normal',
                weight='bold' if nome == 'Total' else 'normal')
        ax.text(-2, y, num(total), ha='right', va='center', fontsize=10, color='#555555')
        for centro, valor in [(p/2, p), (p+(100-p)/2, 100-p)]:
            ax.text(centro, y, pct(valor), ha='center', va='center',
                    fontsize=11, color='white', weight='bold')
        y += 1.03
    y += .40
ax.text(-2, .02, 'n', fontsize=10, color='#555555', ha='right', va='center')
ax.set_ylim(y-.25, -.55)
fig.legend(handles=[Patch(facecolor=vermelho, label='Women'),
                    Patch(facecolor=cinza, label='Men')],
           loc='lower center', bbox_to_anchor=(.5,.025), ncol=2,
           frameon=False, fontsize=12, handlelength=2, columnspacing=2.5)
plt.savefig(output_dir / "g06_professors_by_salary_grade_and_sex.png", dpi=600, facecolor='white')
plt.savefig(output_dir / "g06_professors_by_salary_grade_and_sex_preview.png", dpi=130, facecolor='white')
plt.close()
