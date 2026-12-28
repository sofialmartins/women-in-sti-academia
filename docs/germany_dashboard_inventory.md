# Dashboard data inventory — Germany

**Status:** reviewed inventory; core prepared datasets are documented in data_preparation.md. **Main reference years:** 2023 and 2025 (personnel); winter semesters for institutions and students.

The inventory covers all six supplied source files, with a distinction between the existing research indicators and additional exploration possibilities. It is independent of dissertation titles, sections and numbering. G06–G08 denote the stable repository figure IDs. Inventory IDs are not proposed filenames, dashboard pages or separate datasets. The original source files and figure inputs have not been modified.

## 1. Source register

| Source ID | Original file | Coverage |
| --- | --- | --- |
| DE23 | statistischer-bericht-hochschulpersonal-2110440237005.xlsx | Destatis personnel statistics 2023; published 13 September 2024; 20 statistical tables, each with a structured worksheet |
| DE25 | statistischer-bericht-hochschulpersonal-2110440257005.xlsx | Destatis personnel statistics 2025; published 16 November 2026; 22 statistical tables, each with a structured worksheet |
| DE-GEN | personal_an_hochschulen-21341-0001_2023.csv | GENESIS-Online table 21341-0001, 2023; exported 30 November 2026; German national counts by personnel group and sex |
| DE-IES | destatis_higher_education_institutions_by_type.pdf | Destatis, institutions by type, winter semesters 2023/24–2025/26; as of 13 August 2026 |
| DE-STUD | destatis_students_by_institution_type.pdf | Destatis, students by Land and nationally by institution type, winter semesters 2023/24–2026/27; as of 27 November 2026; latest semester preliminary |
| DE-OWN | bmft r_table_2_5_1.pdf | BMFTR table 2.5.1, institutions by type and Land for selected semesters from 1994/95 through 2025/26; national private ownership (including denominational institutions); updated 13 August 2026 |

The source filename of the BMFTR PDF in the supplied ZIP includes an internal space. No filename changes are made here. The reports permit reproduction and redistribution with source attribution; BMFTR table 2.5.1 specifies Data licence Germany — attribution — version 2.0 (Destatis and DZHW calculations). Retain the original attribution, source links and access dates in data_sources.md. No new external sources were fetched.

## 2. Research indicators and simple exploratory views

| Inventory ID | Indicator / available breakdown | Sources | Existing presentation | Possible simple view |
| --- | --- | --- | --- | --- |
| DE01 | Institution count by type; 428 institutions, including 109 universities in winter 2023/24 | DE-IES; DE-OWN | Text/table | KPI, count or share bars; type and semester selector |
| DE02 | University ownership: 109 total, 23 private including denominational, 86 public by difference in winter 2023/24 | DE-OWN, table 2.5.1 | Text | Count/share bars, semester selector |
| DE03 | Students at all higher education institutions (2,868,311) and universities (1,660,928) in winter 2023/24; all institution types and national totals available for other reported semesters | DE-STUD | Text/table | KPI, count/share bars, semester selector |
| DE04 | All scientific and artistic personnel: 425,751 employment cases in 2023 (178,330 female and 247,421 male) | DE-GEN; DE23 21341-09; DE25 equivalent table | Text | Count/share bars, year selection |
| DE05 | Scientific and artistic personnel in principal employment: 281,588 cases (120,393 female and 161,195 male), of which 229,242 at universities (100,986 female and 128,256 male) in 2023 | DE-GEN; DE23 21341-09; DE25 equivalent | Text/table | Total vs universities; sex distribution for each scope |
| DE06 | Personnel categories in principal employment: Professoren, Dozenten und Assistenten, scientific/artistic employees, and teachers with specific duties; sex and totals | DE-GEN; DE23/DE25 21341-05 and 21341-12, with table-specific scope | Text, category descriptions | Grouped bars; choose personnel group and institution type where available |
| DE07 | Professoren across higher education institutions: 51,873 (14,934 female, 36,939 male) in 2023; 52,329 (15,876 female, 36,453 male) in 2025 | DE-GEN; DE23/DE25 21341-05 | Text | KPI, counts/percentages by year |
| DE08 | Professoren specifically at universities: 26,325 (7,643 female, 18,682 male) in 2023; 26,449 (8,133 female, 18,316 male) in 2025 | DE23/DE25 21341-05 | Text; G06 2023 reference | Simple sex bars, count and share by year |
| DE09 | Salary grades/appointment designations of Professoren at universities (C4, C3, C2 permanent/temporary, W3, W2, Juniorprofessoren, visiting professors); sex | DE23/DE25 21341-05 | G06 (2023) | Ordered grouped bars, female share within grade, year selector |
| DE10 | Professoren at universities plus pedagogical and theological higher education institutions: 26,855 (7,857 female, 18,998 male) in 2023; 26,972 (8,343 female, 18,629 male) in 2025 | DE23/DE25 21341-12; cross-check with 21341-05 | Text, G07 and G08 (2023) | KPI, sex composition, count/share comparison |
| DE11 | Professoren in the selected STI fields of the combined institution scope: 7,606 (1,310 female, 6,296 male) in 2023; 7,678 (1,449 female, 6,229 male) in 2025 | DE23/DE25 21341-12, sum of the 14 selected source rows | Text, G07 and G08 (2023); 2025 update in text | KPI, share of all fields, sex distribution, two-year bars |
| DE12 | Selected STI fields by broad field group: mathematics/natural sciences and engineering, separated by sex; exact counts checked below | DE23/DE25 21341-12 | Text | Counts, female share within each group, composition of female Professoren |
| DE13 | Selected STI fields by individual teaching and research area × sex: 14 selected source rows, including combined Physics/Astronomy | DE23/DE25 21341-12 | Classification and selection described; detailed counts not plotted | Field selector; horizontal bars; absolute counts vs percentages |
| DE14 | 2023 and 2025 change in female participation in the overall combined institution scope and selected STI fields; use exact counts instead of rounded stated shares | DE10–DE13 | Text | Paired year bars; change in percentage points |

## 3. Additional available data (not a commitment to extend the research scope)

The complete workbooks contain a much wider range of official indicators. Retain the full originals and record all table types; use these options only if the researcher selects them. All table IDs below exist in both personnel reports unless marked 2025 only. The structured tabs generally use the prefix csv-. The 2023 structured worksheet for table 21341-14 is named csv-21314-14 (source typo), while the 2025 tab uses csv-21341-14. The layout tables carry definitions and footnotes that structured tabs omit.

| Table ID | Available data and breakdowns | Potential use / qualification |
| --- | --- | --- |
| 21341-b01 (2025 only) | Personnel by Land, total / scientific-artistic / administrative-technical-other | Regional overview, not a sex breakdown |
| 21341-01 | Personnel, students and student-to-scientific/artistic-personnel ratio by institution type and Land | Regional context; combined university/PH/TH group where provided |
| 21341-02 | All personnel by institution type, Land, principal/secondary employment and sex | Institutional employment composition |
| 21341-03 | Scientific/artistic personnel by institution type, Land, German/foreign citizenship, employment and sex; foreign professors identifiable | Citizenship comparison, not race, ethnicity or migration background; combined institution scope where provided |
| 21341-04 | Student assistants by institution type, Land and sex | Early academic workforce context |
| 21341-05 | Personnel group, employment type, appointment designation, qualification positions, institution type and sex | Career hierarchy, tenure track, research group leadership; totals and subordinate rows overlap |
| 21341-06 | Personnel group, appointment designation, qualification positions, Land and sex | Regional career hierarchy; no simultaneous institution-type axis |
| 21341-07 | Personnel group, appointment designation, qualification positions, broad field and sex | Career-stage composition by field; broad groups, not institution-specific STI selection |
| 21341-08 | Personnel group/employment type, Land, broad field and sex | Regional staff composition by broad field |
| 21341-09 | Personnel group/employment type, Land, institution type and sex | Regional/institutional staff composition |
| 21341-10 | Personnel by named institution, institution type, Land and employment; sex for overall scientific/artistic staff, professor total separately | Institution profiles; does not provide sex-specific professor counts at individual universities |
| 21341-11 | Scientific/artistic staff and upper-level administrative/technical/other staff by institution, Land, highest university qualification and sex | Qualification profile; mixed personnel universe, not professor-only |
| 21341-12 | Scientific/artistic personnel by institution-type grouping, broad field, teaching/research area, employment and personnel group, sex | Core STI data; field-specific university/PH/TH group cannot be separated |
| 21341-13 | Scientific/artistic personnel in full-time equivalents by broad field, appointment/qualification position, funding type and sex | Funding and working-capacity exploration; FTE rather than employment-case counts |
| 21341-14 | Part-time scientific/artistic personnel by broad field, designation/qualification, working-time fraction and sex | Part-time intensity; not a university-only joint cut |
| 21341-15 | Principal scientific/artistic employment by broad field, designation/qualification, full-time/part-time, permanent/fixed-term and sex | Employment conditions; no institution-type × detailed STI-field joint breakdown |
| 21341-16 | Scientific/artistic staff by citizenship and broad field | Country/continent profile; no sex or professor-specific breakdown |
| 21341-17 | Permanent principal scientific/artistic employment by institution grouping, broad field, personnel group, designation and projected year of reaching age 65; mean/median age | Age structure / replacement prospects; no sex breakdown; reaching 65 is not confirmed retirement |
| 21341-18 | Lifetime professors by field, prior qualification at first lifetime appointment and sex | Academic pathways (e.g. habilitation, junior professorship, tenure track); narrower permanent appointment universe |
| 21341-19 | Administrative/technical/other staff by field, personnel category, employment and sex | Wider institutional context; outside professor-only focus |
| 21341-20 | University leadership by type, Land, role and sex | Leadership representation; distinct population from Professoren |
| 21341-21 (2025 only) | Number of institutions by Land and type in personnel-statistics reporting year | Coverage context; distinguish from winter-semester student-statistics institution totals |

Additional PDF-based cuts: DE-IES provides six institution types and national totals for three semesters; DE-OWN provides institution categories by Land over selected historical semesters and a separate national private-ownership series; DE-STUD provides regional student totals, national type totals, total women, foreign students, Bildungsinländer and median age at the reported levels, with missing cells/latest provisional values retained. These are separate marginal distributions, not a joint student sex × institution × Land dataset. The institution ownership PDF defines its counts as institutions included in student statistics; institutions with multiple sites are counted once at headquarters. Private ownership is nationally reported by type, not a separate private/public split for every Land.

The 2025 methodological information additionally reports national all-personnel counts in four sex categories (809,410 total: 354,711 male, 453,502 female, 448 diverse, 749 without a civil-register entry). This is a separate all-personnel transparency statistic, not available for Professoren × STI at those four categories.

## 4. Verification of the core STI indicators

The same 14 selected source labels were found in the grouped university/PH/TH block of table 21341-12 for both years. Summing the published professor counts (total, male, female) for exactly those rows reproduces the research's 2023 and 2025 totals. The original German labels are retained here for precise source matching.

| Year | Scope | Total | Female | Male | Female share |
| --- | --- | ---: | ---: | ---: | ---: |
| 2023 | Universities only; all fields (21341-05) | 26,325 | 7,643 | 18,682 | 29.03% |
| 2023 | Universities + PH + TH; all fields (21341-12) | 26,855 | 7,857 | 18,998 | 29.26% |
| 2023 | Universities + PH + TH; selected STI | 7,606 | 1,310 | 6,296 | 17.22% |
| 2023 | Selected mathematics/natural sciences | 4,180 | 824 | 3,356 | 19.71% |
| 2023 | Selected engineering | 3,426 | 486 | 2,940 | 14.19% |
| 2025 | Universities only; all fields (21341-05) | 26,449 | 8,133 | 18,316 | 30.75% |
| 2025 | Universities + PH + TH; all fields (21341-12) | 26,972 | 8,343 | 18,629 | 30.93% |
| 2025 | Universities + PH + TH; selected STI | 7,678 | 1,449 | 6,229 | 18.87% |
| 2025 | Selected mathematics/natural sciences | 4,182 | 889 | 3,293 | 21.26% |
| 2025 | Selected engineering | 3,496 | 560 | 2,936 | 16.02% |

Selected mathematics/natural sciences source rows: Mathematik, Naturwissenschaften allgemein; Mathematik; Physik, Astronomie (one combined field in both source sheets); Chemie; Geowissenschaften (ohne Geographie).

Selected engineering source rows: Wirtschaftsingenieurwesen mit ingenieurwissenschaftlichem Schwerpunkt; Bergbau, Hüttenwesen; Maschinenbau/Verfahrenstechnik; Elektrotechnik und Informationstechnik; Verkehrstechnik, Nautik; Bauingenieurwesen; Vermessungswesen; Informatik; Materialwissenschaft und Werkstofftechnik.

The full official broad-group totals in table 21341-12 include fields excluded by the researcher. They must not replace the selected subtotals above. G06 salary-grade input counts and G07 totals were also matched to the 2023 source report. The exact 2025 sex counts were recovered from the workbook, not inferred from rounded percentages.

## 5. Methodological notes and constraints

- The unit is an employment case (Beschäftigungsfall), not necessarily a unique person; principal employment (hauptberuflich) is not identical to full-time employment (Vollzeit). Maintain the German category Professoren, a particular academic status, not the entire teaching workforce.
- Table 21341-05 distinguishes universities, pedagogical higher education institutions (PH) and theological higher education institutions (TH). The field breakdown 21341-12 combines them for the research universe. Never label 26,855 / 26,972 or the STI totals as university-only.
- The personnel reports measure staffing at the annual reference date; institutional and student PDF data use winter semesters. Students are not necessarily undergraduates only. For the 2025 reporting year, table 21341-21 gives 424 institutions and 118 universities; winter 2025/26 institution statistics give 421 and 112. In winter 2024/25 the two supplied institution PDFs also differ slightly (Destatis 422; BMFTR 421). Keep these source-specific measures distinct and check reporting coverage/revision before presenting a harmonized series.
- The source methodology states that diverse or unrecorded sex categories are assigned to male/female in published breakdowns for confidentiality (2023: in confidentiality cases; 2025: published tables). The four-category national total in the 2025 notes does not identify four-category Professoren or STI distributions. Do not treat statistical sex as self-identified gender. 
- Citizenship data exist in tables 21341-03 and 21341-16, but cannot be substituted for migration background, race/color or ethnicity. The supplied source tables do not enable a Brazilian-style analysis of race/color or special-education conditions among STI professors.
- The 2025 report documents a revision of the field classification (e.g. sport and law/economics/social science group changes). The 14 selected source labels match in the two years, but any wider field-level time comparison requires a classification crosswalk. A paired comparison of 2023 and 2025 is not an annual time series.
- Do not automatically treat a dash, dot, blank or other symbol as zero; use the official legend and relevant footnotes. Keep aggregate and subordinate rows (e.g. darunter, Zusammen) separate to avoid duplicate counts; do not reconstruct confidential cells by subtraction.
- Salary-grade designations indicate appointment categories rather than actual earnings. Juniorprofessoren is the source label; do not automatically equate all junior professors to an explicitly recorded W1 salary grade. Tenure-track subgroup counts overlap the appointment totals.
- All analytical views must show reference year, reporting universe, unit, source and relevant limitations; only enable joint filters actually provided by a source table. No architecture, new data extraction package, dashboard or change to research methodology is decided by this inventory.

## 6. Implementation status

The core Germany personnel datasets have been prepared from both years and checked against the supplied sources. Selected national PDF context is transcribed separately. Additional table dimensions remain inventoried but are not automatically introduced into the research scope. See data_preparation.md.
