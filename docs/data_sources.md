# Data sources

The project uses Brazilian and German official education statistics to describe women in higher education teaching and selected science, technology and innovation (STI) fields. Eight original figure CSVs reproduce the researcher's notebook inputs. Additional CSVs are prepared from supplied aggregate exports, official workbooks, documented PDF transcriptions and comparative integration. Publication and access information below follows the researcher's dissertation references.

## Statistical sources

| Source ID | Publisher and title | Reference period / table | Use |
| --- | --- | --- | --- |
| BR_CENSUS_2023 | Inep, *Censo da Educação Superior 2023*, protected microdata accessed through SEDAP+ (cited as Brasil, 2026) | 2023 | Brazilian teaching staff and STI analysis; comparative figures |
| BR_CENSUS_REPORT_2023 | Inep, *Resumo técnico do Censo da Educação Superior 2023* (2024a); *Censo da Educação Superior 2023: notas estatísticas* (2024b) | 2023 | Brazilian higher education contextualization |
| BR_CINE_2019 | Inep, *Manual para classificação dos cursos de graduação e sequenciais: CINE Brasil* (2019) | CINE Brasil classification | Definition and selection of STI fields |
| DE_PERSONNEL_2023_05 | Destatis, *Statistischer Bericht: Statistik des Hochschulpersonals 2023* (2024) | 21341-05 | Professoren in universities, remuneration categories |
| DE_PERSONNEL_2023_12 | Same report | 21341-12 | Professoren by teaching and research field, including university, pedagogical and theological higher education institutions |
| DE_PERSONNEL_2023_GENERAL | Destatis GENESIS-Online table 21341-0001 and 2023 personnel report | National data / 21341-09 | Scientific and artistic personnel (legacy source identifier) |
| DE_PERSONNEL_2023_09 | Destatis 2023 personnel report | 21341-09 | Scientific and artistic personnel by institution type and employment |
| DE_PERSONNEL_2025_09 | Destatis 2025 personnel report | 21341-09 | Scientific and artistic personnel by institution type and employment |
| DE_PERSONNEL_2025_05 | Destatis 2025 personnel report | 21341-05 | Principal personnel groups and university appointment grades |
| DE_PERSONNEL_2025_12 | Destatis, *Statistischer Bericht: Statistik des Hochschulpersonals 2025* (2026c) | 21341-12 | Latest-year update discussed in dissertation |
| DE_INSTITUTIONS | Destatis, *Hochschulen nach Hochschularten* (2026a) | Winter semesters 2023/24–2025/26; snapshot dated 13 Aug 2026 | Institutions by type |
| DE_STUDENTS | Destatis, *Studierende nach Bundesländern: insgesamt nach Bundesländern und tiefer gegliederten Angaben* (2026b) | Winter semesters 2023/24–2026/27 (latest preliminary); snapshot dated 27 Nov 2026 | Students by institution type |
| DE_OWNERSHIP | BMFTR, *Hochschulen nach Hochschularten und Ländern* (2026) | Table 2.5.1, winter semesters 2023/24–2025/26 selected; last updated 13 Aug 2026 | Institutional ownership |
| BR_STI_INDICATORS_2025 | MCTI, *Indicadores nacionais de ciência, tecnologia e inovação: 2025* (2025), Tables 7.1 and 7.2, pp. 135 and 137 | 2000–2023 | R&D expenditure in cross-national context |

## Access and citation links

- Inep, [SEDAP+ platform](https://plataformasedap.inep.gov.br/). Dissertation access date: 26 November 2026. Access to protected source microdata is restricted.
- Inep, [Censo da Educação Superior — resultados](https://www.gov.br/inep/pt-br/areas-de-atuacao/pesquisas-estatisticas-e-indicadores/censo-da-educacao-superior/resultados). Dissertation access date: 3 November 2026.
- Inep, [CINE Brasil manual](https://download.inep.gov.br/pesquisas_estatisticas_indicadores_educacionais/cinebrasil/manuais/manual_cine_brasil_3_versao.pdf). Dissertation access date: 6 November 2026.
- Destatis, [Statistik des Hochschulpersonals 2023](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bildung-Forschung-Kultur/Hochschulen/Publikationen/Downloads-Hochschulen/statistischer-bericht-hochschulpersonal-2110440237005.html). Dissertation access date: 9 December 2026. Original workbook: `statistischer-bericht-hochschulpersonal-2110440237005.xlsx`.
- Destatis, [Higher education statistics publications](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bildung-Forschung-Kultur/Hochschulen/_inhalt.html#_f7h0yo7x4). Dissertation access date: 10 December 2026. Original 2025 workbook: `statistischer-bericht-hochschulpersonal-2110440257005.xlsx`.
- Destatis, [Hochschulen nach Hochschularten](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bildung-Forschung-Kultur/Hochschulen/Tabellen/hochschulen-hochschularten.html). Dissertation access date: 30 November 2026. Local snapshot: `destatis_higher_education_institutions_by_type.pdf`.
- Destatis, [Studierende nach Bundesländern](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bildung-Forschung-Kultur/Hochschulen/Tabellen/studierende-insgesamt-bundeslaender.html). Dissertation access date: 30 November 2026. Local snapshot: `destatis_students_by_institution_type.pdf`.
- BMFTR, [Table 2.5.1](https://www.datenportal.bmftr.bund.de/portal/de/Tabelle-2.5.1.html). Dissertation access date: 2 December 2026. Local PDF: `bmft r_table_2_5_1.pdf`. Data attribution: Destatis and DZHW calculations. Licensed under [Data licence Germany – attribution – version 2.0](https://www.govdata.de/dl-de/by-2-0).
- MCTI, [Indicadores nacionais de ciência, tecnologia e inovação: 2025](https://repositorio.mcti.gov.br/handle/mctic/7702). Dissertation access date: 15 December 2026.

Both German workbooks and the GENESIS CSV were inspected and used in the preparation script. The six German sources are retained under data/germany/source/. The two Brazilian published reports are under data/brazil/source/ and the MCTI publication under data/comparative/. Any product-specific restrictions should be checked alongside Destatis's [general copyright notice](https://www.destatis.de/EN/Service/Legal-Notice/CopyrightGeneral.html). Derived tables and figures should be identified as the researcher's own selections, calculations or presentations.

## Aggregate CSV index

| Figure | Data folder | Original SQL query references / German table |
| --- | --- | --- |
| G01 | brazil/aggregated | 16–18, 22 |
| G02 | brazil/aggregated | 28 |
| G03 | brazil/aggregated | 24 |
| G04 | brazil/aggregated | 25, 27 |
| G05 | brazil/aggregated | 29–31 |
| G06 | germany/aggregated | 21341-05 |
| G07 | germany/aggregated | 21341-12 |
| G08 | comparative | 16–17, 19–20; 21341-12 |

These query references are a traceability aid, not a claim that queries were rerun. The original eight figure CSVs intentionally remain 2023 only. For additional datasets and 2025 data, see data_preparation.md.

## Variable definitions and limitations

- `year`: statistical reference year; all eight original figure CSVs contain 2023 inputs; additional files may include other years or winter semesters.
- `female_count`, `male_count`, `count`, `total`: counts in the specified statistical population, not percentages. `sex` preserves the two original categories used in the notebook, translated into English.
- `category`, `race_color`, `salary_group`: English display labels translated from the original chart categories. See [category_labels.md](category_labels.md) for the crosswalk. Line breaks from display labels have been normalized to spaces. G01 category labels omit embedded sample-size and percentage text because counts are stored separately.
- `is_total`: 1 means an explicitly supplied total row and 0 a detail row. Do not add the total to its components.
- `scope`: `all_fields` represents the reference universe specific to each chart; `selected_sti_fields` represents the research-defined STI subset. Do not add these nested universes. G05 reproduces detail rows; its displayed total is calculated by summing the supplied groups in the original script.
- G01–G05 count distinct masked person identifiers within their query groups. Membership across groups may overlap; do not assume group-level counts can generally be aggregated as globally distinct persons. The original G02 and G05 chart sums are retained as supplied.
- G04: blank counts with `not_returned` are not zeros. Do not infer values for suppressed categories by subtraction or imputation. The repeated `reference_total` is the separately reported overall reference count used in the figure, not a race-specific denominator; do not sum it across rows.
- In Brazilian data, “professor” denotes higher education teaching staff (docentes). Germany's Professoren category reflects a specific academic rank. G06 is university-only; G07 and G08 use the grouped German university, pedagogical and theological institutions because of the available field-level breakdown. G08's Brazilian general universe is limited to teachers identifiable through course linkage. The two national populations are not operationally equivalent.
- `source_id` links each row to the source register above.

## Disclosure and versioning

The SEDAP+ FAQ supplied by the researcher states that data released after the platform's prescribed workflow can be used for academic, research or dissemination purposes with source attribution and site access information. The SEDAP+ datasets use supplied aggregate values; individual release status was not independently verified. Do not publish protected microdata, unreleased results, credentials or attempts to infer suppressed cells. The FAQ concerns released data and does not explicitly establish permission to distribute all internal query metadata.

The original notebook and SQL were not modified. The figure inputs were checked against original charts and supplied aggregate exports; the additional preparation steps were executed and tested. The protected source databases were not queried. See data_preparation.md for the dataset register.
