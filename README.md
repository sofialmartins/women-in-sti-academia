# Women in STI Academia

**Gender inequalities in university academia in Brazil and Germany**

This repository accompanies the master's research of **Sofia Martins** in Political Science at the University of São Paulo (USP). It documents the quantitative component of a broader investigation of gender inequalities among women professors in science, technology and innovation (STI).

The project combines official education statistics, SQL, Python data preparation, descriptive statistics and reproducible visualizations. The main comparative reference year is 2023, with German personnel data for 2025 and additional institutional, student and R&D context. An interactive dashboard is planned; it is not yet implemented.

## Research scope

- Women's representation in higher education and selected STI fields.
- Institutional sectors, academic organization and disciplinary fields.
- Race/color and recorded disability, autism/developmental conditions and giftedness in Brazil.
- Professorial salary grades and appointment categories in Germany.
- Cross-national similarities, differences and limits of statistical representation.

The research is informed by *data feminism* (D'Ignazio and Klein, 2020), emphasizing intersectionality, data provenance, and critical examination of official classifications.

The Brazilian analysis draws on the 2023 Higher Education Census (Inep), accessed through SEDAP+, with a research-defined selection of 28 detailed CINE Brasil codes. The German analysis uses Destatis personnel statistics, selecting 14 published teaching and research field rows, together with official education statistics and BMFTR's data portal.

The two national personnel populations are not operationally equivalent: Brazil counts distinct masked person identifiers within a query, whereas Germany counts employment cases. The Brazilian category docentes is broader than the German academic rank Professoren. German field-level data combine universities with pedagogical and theological higher education institutions. These differences are preserved rather than treated as identical classifications.

## Repository structure

```text
women-in-sti-academia/
├── sql/
│   └── brazil/                       # 31 post-audit SQL queries
├── python/
│   ├── brazil/                       # G01–G05 and data preparation
│   ├── germany/                      # G06–G07 and data preparation
│   └── comparative/                  # G08 and comparative integration
├── data/
│   ├── brazil/
│   │   ├── source/
│   │   │   ├── sedap+_csv/           # 31 aggregate query exports
│   │   │   └── ...                  # official reports and references
│   │   └── aggregated/              # 19 analytical and figure CSVs
│   ├── germany/
│   │   ├── source/                  # two workbooks, GENESIS CSV, three PDFs
│   │   └── aggregated/              # 11 analytical and figure CSVs
│   └── comparative/                  # Single folder for comparative materials
│       ├── 2025_indicadores_cti.pdf
│       ├── higher_education_context.csv
│       ├── sti_comparison.csv
│       ├── rd_expenditure.csv
│       └── g08_female_representation_in_academia_and_sti.csv
├── docs/                            # inventories, data provenance, methods
├── figures/                         # generated when figure scripts run
├── requirements.txt
└── README.md
```

For the national datasets, source files and analysis-ready datasets are separated. The comparative folder deliberately keeps its publication and analytical CSVs together. The two public Inep registration microdata CSVs are **not needed** for these scripts and should remain in a separate local archive rather than in the Git repository. The original protected microdata accessed through SEDAP+ are not included. The public statistical dictionary and questionnaires can be retained as reference documents. The G08 CSV retains its original location for compatibility. The repository-level .gitignore excludes the two public registration microdata CSVs, common temporary files, local Python environments and local secrets. Before any upload, verify that only the intended, released and reusable files are included.

## Reproduce the data preparation and figures

Use Python 3 (the researcher tested the scripts using Python 3.13 on Windows). From the repository root:

```bash
python -m pip install -r requirements.txt
python python/brazil/prepare_brazil_data.py
python python/germany/prepare_germany_data.py
python python/comparative/prepare_comparative_data.py
```

The preparation scripts produce 12 Brazilian, six German and two comparative CSVs from the supplied aggregate exports or official workbooks. The comparative step requires the national datasets and the separately documented CSV transcriptions of official PDFs. The scripts perform validation, refuse to overwrite a differing existing output, and leave the original inputs and eight figure datasets unchanged.

The remaining PDF-based datasets were transcribed and validated against their source tables, not generated by these scripts. See [Data preparation and analytical datasets](docs/data_preparation.md).

To reproduce any of the original eight visualizations, execute its script independently. For example:

```bash
python python/comparative/g08_female_representation_in_academia_and_sti.py
```

Outputs are saved in the corresponding subfolder under figures/. Times New Roman is preferred in the original figure designs; the font may differ by operating system. The figure inputs reproduce the audited notebook values; the additional reusable datasets allow further exploration and are not all inputs to those original figures.

## Figure index

| ID | Context | Visualization |
| --- | --- | --- |
| G01 | Brazil | STI professors by university sector |
| G02 | Brazil | STI professors by broad CINE Brasil field and sex |
| G03 | Brazil | STI professors by race/color and sex |
| G04 | Brazil | STI professors with affirmative special-education records by race/color and sex |
| G05 | Brazil | Professors by institution type and sex, overall and STI |
| G06 | Germany | Professoren by salary grade and sex |
| G07 | Germany | Professoren by sex, overall and STI |
| G08 | Comparative | Female representation in academia and STI |

## Documentation

- [Data sources](docs/data_sources.md) — source register, references, access dates and limitations.
- [Data preparation](docs/data_preparation.md) — dataset index, reproducibility and verification.
- [SQL inventory](docs/sql_inventory.md), [Brazilian query-output inventory](docs/brazil_source_inventory.md) and [Python inventory](docs/python_inventory.md).
- [Brazil inventory](docs/brazil_dashboard_inventory.md), [Germany inventory](docs/germany_dashboard_inventory.md) and [Comparative inventory](docs/comparative_dashboard_inventory.md) — available indicators, scopes and potential use. These are independent of dissertation numbering.
- [German PDF context transcription](docs/germany_pdf_context_transcription.md) and [Brazilian/comparative PDF context](docs/brazil_and_comparative_pdf_context.md).
- [Category labels](docs/category_labels.md) — translations and source-category mapping.

## Data access, reuse and limitations

Only results released under the SEDAP+ workflow may be redistributed with source attribution. The SQL requires authorized access to the applicable SEDAP+ environment; the protected microdata and credentials are not included. Individual release status and any small-cell disclosure conditions must be checked by the researcher before transferring supplementary outputs to GitHub or publishing a dashboard. A private repository is not a substitute for release permission. Blank/unreturned values must not be interpreted as zero or reconstructed.

National classifications differ, including binary published sex categories, race/color and the availability of other social dimensions. The German source employs confidentiality-related assignment of diverse or unrecorded sex categories in certain published breakdowns. Citizenship is not equivalent to race/color or migration background. Contextual R&D figures are descriptive and do not establish causal relationships.

For university ownership in Brazil, the researcher retains the SEDAP+ query results as the primary analysis (113 public, 92 private). The published Inep table gives 116 public and 89 private. The 2023 public IES registration file contains three universities classified as administrative code 7 (Especial), counted as private by Q12; the published totals are consistent with grouping those three with public institutions. Both sources are documented without claiming that the official publication explicitly states this grouping.

The official reports and tables remain attributed to their publishers; review source-specific reuse terms. No license has yet been selected for the original code and documentation. This research repository is in development.

## AI use disclosure

Generative artificial intelligence (ChatGPT, OpenAI) was used in the development of this repository to assist with drafting, reviewing and refactoring SQL and Python code, debugging, data organization and preparation, consistency checks, translation, and technical documentation.

The research design, selection and delimitation of data sources, methodological decisions and interpretation of the statistical results remain the responsibility of the author. AI-assisted checks complement, rather than replace, validation against official statistical sources and critical methodological assessment. The author retains responsibility for the accuracy, transparency and integrity of the repository.

## Interactive Research Dashboard

As a complementary research dissemination initiative, this project includes an interactive dashboard exploring gender inequalities in Science, Technology and Innovation across Brazilian and German higher education systems.

- [Explore the interactive dashboard](https://datastudio.google.com/reporting/f6ba6d52-9e59-4550-bac1-2e9a3725957e)
- [Dashboard repository and documentation](https://github.com/sofialmartins/women-in-sti-academia-lookerdashboard)

## Author

**Sofia Martins**  
Master's research in Political Science, University of São Paulo (USP), Brazil

Reference: D'Ignazio, C., & Klein, L. F. (2020). *Data Feminism*. MIT Press.
