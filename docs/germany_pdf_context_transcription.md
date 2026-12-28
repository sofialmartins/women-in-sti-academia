# Germany — PDF context data

Three analysis-ready CSVs were transcribed from the original supplied PDF snapshots. This is a documented manual transcription, independent of the Python personnel-workbook extraction. No original PDF or existing chart CSV is modified. The national indicators cover the institutional and student context used in the research and adjacent semesters available in the snapshots. The full PDFs remain in data/germany/source; historical and regional breakdowns and additional student characteristics are catalogued in the German inventory but are not transformed in this package.

| Analysis CSV | Original source and location | Reference periods |
| --- | --- | --- |
| institutions_by_type.csv | Destatis, Hochschulen nach Hochschularten, snapshot of 13 August 2026; destatis_higher_education_institutions_by_type.pdf, p. 1 | Winter 2023/24–2025/26 |
| students_by_institution_type.csv | Destatis, Studierende nach Bundesländern, snapshot of 27 November 2026; destatis_students_by_institution_type.pdf, p. 1 | Winter 2023/24–2026/27; 2026/27 preliminary |
| universities_by_sector.csv | BMFTR, Hochschulen nach Hochschularten und Ländern, table 2.5.1 (updated 13 August 2026); bmft r_table_2_5_1.pdf, pp. 6–7 | Winter 2023/24–2025/26 |

Transcription checks: the six component counts in each institution/student period sum to the respective separately published national total. In 2023/24, the institution total is 428, including 109 universities; the student total is 2,868,311, including 1,660,928 university students. The published 2023/24 BMFTR university total is 109, of which 23 are privately maintained including denominational universities. The public count of 86 is calculated as total minus private, not directly reported. The same calculation is used for the adjacent semesters. The students PDF was checked visually against the supplied image table.

## Scope and display conventions

- winter_semester is a string identifying the statistical reference period, not an annual personnel reporting year.
- is_total=1 identifies the published overall row; do not add it to detail rows.
- Counts are integers; percentages can be calculated from explicit denominators when appropriate. No rounded source percentages were reconstructed.
- data_status=preliminary preserves the 2026/27 first preliminary student result.
- The source's student counts include students in higher education, not undergraduate enrollments alone.
- The institution type categories are descriptive English translations of the original German terms; they are not claims of equivalence to Brazilian categories.
- BMFTR counts are based on institutions in the student statistics. Institutions with several locations are counted at the headquarters. Private includes denominational institutions, and the public count is a complement within that source. Do not combine counts across sources to fill gaps.
- For 2024/25 the Destatis institution snapshot reports 422 total institutions, while BMFTR reports 421. Keep the original source-specific values; the university totals in both are 109. The personnel-statistics reporting year 2025 also has its own institutional coverage and must not be treated as a winter-semester institution count.
- The BMFTR data are credited to Destatis and DZHW calculations, Data licence Germany — attribution — version 2.0: https://www.govdata.de/dl-de/by-2-0. The Destatis source references and access dates are in data_sources.md.
