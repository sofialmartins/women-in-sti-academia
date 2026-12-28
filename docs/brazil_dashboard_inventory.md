# Dashboard data inventory — Brazil

**Status:** reviewed inventory; prepared datasets are documented in data_preparation.md. **Reference year:** 2023.

This inventory links the research material, the 31 numbered post-audit SQL queries, their corresponding original CSV exports, and the existing chart datasets. It covers available analytical cuts rather than prescribing a folder structure, a dashboard layout, or one dataset per chart. The numbered query references identify the matching SQL and source CSV files already in the repository. G01–G08 are repository figure IDs, independent of dissertation numbering. This inventory is not tied to the dissertation structure, titles, or numbering.

## 1. Available data and potential views

| Inventory ID | Indicator / available breakdown | Source | Existing presentation | Possible simple view |
| --- | --- | --- | --- | --- |
| BR01 | All higher education institutions, by academic organization (5 categories); total 2,580, including 205 universities | Q07 | Text and table; full breakdown in source CSV | KPI, bar chart, share of institutions |
| BR02 | Universities by administrative sector: 113 public and 92 private | Q11–12 | Text and table | Count or percentage bars |
| BR03 | Undergraduate enrollments at universities: 5,296,486 of 9,976,782 national enrollments (53.1% reported) | Inep statistical notes (2024b), Table 2; technical summary (2024a), Table 13 | Text and table | KPI, share calculated from exact enrollment counts |
| BR04 | All recorded distinct professor identifiers (382,116); active professors (368,290) | Q01, Q03; Q02 is a separate non-null code-count check | Text and table | KPIs; active share |
| BR05 | Professor employment status (five codes, including active) | Q13 | Active status discussed in text; other codes in source CSV | Table or bars after verifying official labels and scope |
| BR06 | Active professors across all institution types, by sex: 174,958 female / 193,332 male | Q04 | Text and table | Count or percentage bars, KPI |
| BR07 | Active professors by academic organization; organization × sex; universities: 195,396 (93,207 female / 102,189 male) | Q05–06, Q10, Q14 | University totals in text and table; full breakdown in source CSV | Select organization; counts and sex shares |
| BR08 | Active university professors by sector and sector × sex: public 141,502; private 53,894 | Q08–09, Q15 | Text and table | Public/private count bars; sex composition within each sector |
| BR09 | Active professors linked to courses with nonempty CINE codes across all institution types (356,741); organization × sex | Q30–31 | G05 | Compare all active vs CINE-identifiable by organization; toggle count/percent |
| BR10 | Active course-linked university professors: 187,826; sex and sector (separate breakdowns); reduction of 7,570 relative to 195,396 | Q19–21, Q10; Q08–09 for sector reductions; Q31 university rows cross-check sex counts | Text; G05 and G08 use the corresponding university reference population | Scope funnel / nested bars, coverage percentage, reduction by sector |
| BR11 | Active university professors in selected STI fields: 52,432; 18,029 female / 34,403 male | Q16–17 | Text; G01, G08 | KPIs, simple gender composition bars, STI share of course-linked population |
| BR12 | STI university professors by sector and sector × sex: public 41,503; private 10,929 | Q18, Q22 | G01 | Select sector; absolute counts, sex percentages, compare with all active university professors (BR08, different scope) |
| BR13 | Active professors in STI by institution type × sex (all five types) | Q29 | G05 | Organization selector; separate counts and shares; compare with CINE-identifiable organization groups (BR09) |
| BR14 | STI university professors by broad CINE field × sex (05, 06, 07); 28 detailed fields define the selection, not the granularity of the counts | Q28; CINE classification table | G02 | Counts by field, female share within field, distribution of female professors across fields |
| BR15 | Recorded race/color categories, all recorded professors (no active filter, no sex breakdown) | Q23 | Category check; full counts in source CSV | Optional contextual table; do not present as active population or STI |
| BR16 | STI university professors by race/color × sex, including not declared: 12,206 | Q24 | G03 | Race/color counts, female share within category, composition of female/male group, missing-information share |
| BR17 | STI university professors by general special-education indicator × sex (no, yes, information unavailable); 235 affirmative records (89 female / 146 male); 11,374 unavailable | Q25 | Text; reference population for G04 | Status counts/percentages, data-completeness indicator, sex distribution of affirmative records |
| BR18 | Affirmative special-education records by mutually specified category × sex (disability only, TGD/ASD only, giftedness only, overlapping conditions) | Q26 | Descriptive table | Simple table or grouped bars; disclosure review for small counts |
| BR19 | Affirmative special-education records by race/color × sex (not by specific condition) | Q27 | G04 | Table or counts by category; visibly mark unreturned cells |

**Coverage:** All 31 SQL query IDs are accounted for. BR03 is an additional published contextual statistic, not a SEDAP+ CSV result. The existing scripts and CSVs remain untouched. The inventory includes both figure inputs and previously unplotted results.

## 2. Methodological reference material (not additional counts)

- The CINE Brasil classification table: three broad fields, selected specific and 28 detailed fields, with codes and inclusion/exclusion rationale (Inep, 2019). Use as a scope reference table, not as a count of professors by detailed field.
- Source variable definitions: (binary statistical sex, official race/color categories, disability/TGD/ASD/giftedness), representational limits and source access conditions.
- Course-based classification, not department, research specialty or academic training; limitations for professors without undergraduate/sequential course linkage.
- Source, reference year, denominator and unit must accompany each visualization. Distinct masked person identifiers are counted within each query/group; these are not automatically equivalent to employment links or German Professoren.
- Any public dashboard must use only released SEDAP+ outputs with appropriate attribution; this inventory does not independently certify individual output release.

## 3. Cross-checks and points to address before implementation

- Q01 and Q02 both return 382,116, but Q02 counts non-null professor codes, not distinct person identifiers. Keep it as a methodological check, not a second independent indicator.
- Q04 originally had erroneous appended text labels; the researcher corrected those labels in the repository export. Code 1 = female (174,958); code 2 = male (193,332). Numeric counts are unchanged; the updated file hash is documented.
- Q05 contains all five organizations although its current filename mentions universities.
- Q13 records codes 2–5 without text labels. Verify labels in the corresponding census dictionary before public presentation.
- Q19–21 use course joins without the explicit nonempty CINE filter of Q30–31. Q19 sex counts and Q31 university rows agree exactly in the available exports, but the query definitions remain distinct.
- Some administrative-sector queries treat code 6 differently. Preserve the audited results; document classifications and do not extrapolate the absence of residual categories beyond checked cuts.
- Q25 affirmative total = 235; Q27 returns counts totaling 234. Unreturned cells are not zero, and the difference must not be used to infer any missing category. No imputation or additional potentially disclosive subtraction.
- Counts for Q26 and Q27 have small or unreturned categories. Review release conditions before visualizing, exporting, or offering new derived combinations. A missing race declaration or unavailable special-education response is a distinct category, not a negative response.
- Q23 is not restricted to active professors; it is not directly interchangeable with Q24 (active STI university professors).
- Q28 supplies three broad field categories. No 28-field count breakdown or field × sector × race × sex intersection is available in these CSVs. Additional approved outputs would be needed to enable such filters. The general course-linked sex and sector distributions are separate; do not manufacture their joint breakdown.
- The exact enrollment counts were verified against the published 2023 tables: 5,296,486 of 9,976,782 (53.1%). The published institution-sector breakdown differs from SEDAP+; use the researcher-selected Q11–12 primary classification and document the three code-7 universities. See brazil_and_comparative_pdf_context.md.
- Compare counts or shares only within their defined scope. Do not automatically sum group-level distinct persons, infer suppressed values or force cross-national equivalence.

## 4. Implementation status

The Brazil preparation script and the additional PDF-based datasets are complete. See data_preparation.md for the mapping. The source-query definitions and existing chart inputs remain preserved.
