# Dashboard data inventory — Brazil and Germany

**Status:** reviewed inventory; comparative datasets prepared and tested. **Reference period:** 2023 for personnel and R&D; winter semester 2023/24 for German student and institution statistics.

This inventory builds on the Brazilian and German inventories. It covers research-based comparisons, complementary contextual indicators, and asymmetries in data availability. It is independent of dissertation sections, titles and numbering. G08 refers to the repository figure ID. Inventory entries are not separate dataset filenames or dashboard pages. The original files and figure inputs remain unchanged.

## 1. Comparative indicators

| Inventory ID | Indicator | Brazil | Germany | Source / traceability | Existing presentation / suggested simple view |
| --- | --- | --- | --- | --- | --- |
| COMP01 | Higher education institutions (all types) and universities | 2,580 institutions; 205 universities | 428 institutions; 109 universities | BR01 (Q07); DE01 (DE-IES, DE-OWN) | Text; grouped count bars, separate institution shares (7.9% and 25.5%) |
| COMP02 | University ownership | 113 public, 92 private (55.1%, 44.9%) | 86 public (derived), 23 private including denominational (78.9%, 21.1%) | BR02 (Q11–12); DE02 (DE-OWN, table 2.5.1) | Text/tables; contextual paired percentage bars |
| COMP03 | University share of student population (different levels of study) | 5,296,486 of 9,976,782 national undergraduate enrollments (53.1%) | 1,660,928 university students, 57.9% of 2,868,311 students in all higher education institutions | BR03 (Inep 2024a, Table 13; 2024b, Table 2); DE03 (DE-STUD) | Text/tables; separate labeled KPIs, not directly equivalent enrollment counts |
| COMP04 | University share of the academic workforce (different personnel populations) | 195,396 of 368,290 active professors, 53.1% | 229,242 of 281,588 principal scientific/artistic employment cases, 81.4% | BR04, BR07 (Q03, Q05–06, Q10); DE05 (DE23 21341-09, DE-GEN) | Text; contextual labeled shares, not an equivalent occupation measure |
| COMP05 | Female representation in university teaching / professorial rank, all fields (university-only scope) | 93,207 of 195,396 active university professors, 47.7% | 7,643 of 26,325 university Professoren, 29.0% | BR07 (Q10, Q14); DE08 (DE23 21341-05) | Text; paired percentage bars with population labels |
| COMP06 | Share of selected STI fields in analytically defined reference populations | 52,432 of 187,826, 27.9% | 7,606 of 26,855, 28.3% | BR10–11 (Q17, Q20); DE10–11 (DE23 21341-12) | Text; paired shares with explicit denominator and institution scope |
| COMP07 | Female representation: overall analytical reference universe vs selected STI fields | 47.7% overall, 34.4% STI | 29.3% overall, 17.2% STI | BR10–11 (Q16–17, Q19–20); DE10–11 (DE23 21341-12); G08 CSV | G08; two pairs of percentages and optional count view, each with its own population |
| COMP08 | Difference in female share, selected STI minus overall analytical universe | -13.3 percentage points | -12.0 percentage points | Calculated from exact COMP07 counts; G08 | Text/G08; compare percentage-point gaps, not percentage change |
| COMP09 | National R&D expenditure as share of GDP | 1.19% | 3.11% | MCTI, Indicadores nacionais de ciência, tecnologia e inovação: 2025, pp. 135–137, verified from the supplied MCTI PDF | Text; contextual paired bars |
| COMP10 | National R&D expenditure (US$ billions, purchasing power parity) | US$ 53.4 billion | US$ 179 billion | Same MCTI source, verified from the supplied MCTI PDF | Text; contextual paired bars, separate from GDP shares |

COMP02 uses the researcher-selected SEDAP+ ownership classification (113 public, 92 private); the official Inep publication gives 116 public, 89 private, and the public IES registration file contains three code-7 (Especial) universities. The published totals are consistent with grouping those three with public institutions; the SEDAP+ analysis is preserved. COMP03 and COMP09–10 have been verified against the original provided Inep and MCTI tables; see brazil_and_comparative_pdf_context.md.

## 2. Checked core comparison (G08, 2023)

| Country | Population | Total | Female | Male | Female share |
| --- | --- | ---: | ---: | ---: | ---: |
| Brazil | Active university professors linked to undergraduate/sequential courses (overall reference population) | 187,826 | 89,527 | 98,299 | 47.66% |
| Brazil | Active university professors linked to the selected STI courses | 52,432 | 18,029 | 34,403 | 34.39% |
| Germany | Professoren at universities + pedagogical + theological higher education institutions (all fields) | 26,855 | 7,857 | 18,998 | 29.26% |
| Germany | Professoren at the same grouped institution types within selected STI teaching/research fields | 7,606 | 1,310 | 6,296 | 17.22% |

Female share = female count / total count × 100. STI share = STI count / corresponding overall analytical total × 100. Percentage-point difference = STI female share minus overall female share, calculated before rounding.

| Calculated indicator | Brazil | Germany |
| --- | ---: | ---: |
| STI share of reference universe | 27.92% | 28.32% |
| Female share change in percentage points | -13.28 | -12.03 |

The female and total counts exactly match G08, the supplied Brazilian CSVs and the inspected German workbook. Male counts are separately corroborated by the corresponding national source data. The university-only totals in COMP05 are not the denominators for this field-specific exercise.

## 3. Asymmetric data availability (methodological context, not missing values to fill)

| Dimension | Brazil | Germany | Dashboard treatment |
| --- | --- | --- | --- |
| Statistical unit | Distinct masked person identifiers within each query/group | Employment cases | Preserve national definitions; avoid interpreting absolute counts as equivalent populations |
| Academic occupation | Census category docentes (active higher education teaching staff) | Professoren (specific academic rank); scientific and artistic personnel is broader | Distinguish occupation-specific and workforce-context views |
| Field classification | CINE Brasil attached to undergraduate/sequential courses; three selected broad fields, 28 detailed selection codes | Destatis teaching/research areas attached to personnel; two selected broad groups and 14 source rows | No direct side-by-side field-by-field ranking or forced equivalence; compare the selected overall STI scopes only |
| Institution scope for STI fields | Universities | Universities plus pedagogical and theological higher education institutions (combined source table) | Label clearly; no claim of exact university-only comparison |
| Statistical sex | Two reported categories | Published male/female classifications; diverse/unrecorded categories may be reassigned for confidentiality | Distinguish recorded statistical sex from gender identity; see national methodological notes |
| Race/color | Available for STI university professors | No equivalent categories in the supplied professor-level STI tables | Brazil-only; absent information must not appear as zero |
| Disability, TGD/ASD and giftedness | Recorded indicators and intersection with race/color and sex in selected aggregate cuts | No comparable indicators in the supplied STI professor tables | Brazil-only; preserve unreturned/missing categories and release restrictions |
| Salary-grade hierarchy | Not available in the analyzed Brazilian output | Available in German personnel statistics | Germany-only; do not imply an equivalent national hierarchy |
| Nationality/migration background | No corresponding matched cut among the supplied Brazilian results | Citizenship is available at specified scopes; not equivalent to migration background or race/color | Not a matched cross-country indicator |
| Latest year | 2023 in the present project | 2025 personnel report also available | Default matched comparison to 2023, keep the 2025 update in the Germany view |

The R&D context is descriptive, not evidence of a causal relationship between investment and women's representation. Use source-specific labels and units throughout, avoid constructing synthetic rankings or harmonized cross-tabulations not present in the sources, and preserve SEDAP+ release and disclosure conditions. Do not reconstruct values from unreturned categories. Additional exploratory German statistics remain catalogued in the German inventory; they need not be forced into the comparison.

## 4. Source references and next step

- Inep / SEDAP+, Censo da Educação Superior 2023 (research access 2026) and Inep statistical notes (2024b).
- Destatis, Statistik des Hochschulpersonals 2023 (2024), tables 21341-05, 21341-09 and 21341-12; GENESIS 21341-0001.
- Destatis, institution and student PDF snapshots (2026); BMFTR table 2.5.1 (2026), data attribution Destatis and DZHW calculations, Data licence Germany — attribution — version 2.0.
- MCTI, Indicadores nacionais de ciência, tecnologia e inovação: 2025, pp. 135–137. Source link: https://repositorio.mcti.gov.br/handle/mctic/7702.

The separate national inventories contain the detailed source register and additional dimensions. The comparative preparation script generates the contextual indicators and STI comparison for 2023 using the national prepared data. The independently transcribed R&D series is available for 2000–2023. The dashboard and repository upload remain pending.
