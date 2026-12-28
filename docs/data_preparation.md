# Data preparation and analytical datasets

The repository distinguishes original statistical sources, aggregate query exports, reusable analytical CSVs and figure-specific inputs. All analytical outputs are disaggregated only to the extent supported by the supplied sources. The dataset names and inventory IDs are stable identifiers independent of the dissertation's evolving structure.

## Reproduction workflow

From the repository root, install the dependencies and run the preparation scripts in this order:

```bash
python -m pip install -r requirements.txt
python python/brazil/prepare_brazil_data.py
python python/germany/prepare_germany_data.py
python python/comparative/prepare_comparative_data.py
```

Each script derives its paths from its own location. The preparation scripts validate the inputs and derived counts; if an existing output differs from the proposed result, they stop instead of silently overwriting it. Review discrepancies before deliberately replacing an output. Keep original sources and figure inputs unchanged.

The original eight figure scripts can then be run separately. The five Brazilian, two German and one comparative figure inputs were extracted from the audited notebook and are supplied as CSVs; the preparation scripts do not recreate them. The documented PDF transcriptions are also supplied CSVs rather than automatically extracted by these scripts.

## Brazil

Input: 31 aggregate SEDAP+ exports in `data/brazil/source/sedap+_csv/` (2023 Higher Education Census). Queries are indexed in [sql_inventory.md](sql_inventory.md), with source filenames and checksums in [brazil_source_inventory.md](brazil_source_inventory.md).

The script `python/brazil/prepare_brazil_data.py` creates the following 12 CSVs under `data/brazil/aggregated/`.

| Dataset | SEDAP+ query IDs | Content / scope |
| --- | --- | --- |
| institutions_by_type.csv | Q07 | Higher education institutions by academic organization |
| universities_by_sector.csv | Q11, Q12 | Universities by administrative sector; research classification |
| professor_population_totals.csv | Q01, Q03, Q10, Q17, Q20, Q30; Q02 check | Counts for distinct analytical populations; consult each row's scope |
| professors_by_employment_status.csv | Q13 | Recorded employment status; code 1 is active, other codes retained without unsupported translations |
| active_professors_by_sex.csv | Q04 | Active professors, all institution types |
| active_professors_by_institution_type_and_sex.csv | Q06; Q05/Q14 checks | Active professors by academic organization and sex |
| active_university_professors_by_sector_and_sex.csv | Q15; Q08/Q09/Q14 checks | Active university professors by sector and sex |
| course_linked_university_professors_by_sex.csv | Q19 | Active university professors linked to undergraduate/sequential courses, by sex |
| course_linked_university_professors_by_sector.csv | Q21 | Same analytical population, by sector |
| all_recorded_professors_by_race_color.csv | Q23 | All recorded professors, not just active professors |
| sti_university_professors_by_special_education_status_and_sex.csv | Q25 | Recorded special-education status in the STI university population |
| sti_university_professors_by_special_education_category_and_sex.csv | Q26 | Returned affirmative special-education categories by sex; categories can overlap |

Two supplementary CSVs in the same folder are documented in [brazil_and_comparative_pdf_context.md](brazil_and_comparative_pdf_context.md):

- `undergraduate_enrollments_by_institution_type_and_sector.csv`: published Inep enrollment counts (enrollments, not necessarily unique people).
- `institutions_by_type_and_sector_published.csv`: published institution counts, preserved as a separate reference for the ownership discrepancy.

The five existing G01–G05 inputs in that folder capture the original figure data, including STI representation by sector, fields and race/color and the special-education intersection. See [python_inventory.md](python_inventory.md).

### Brazil: validation and interpretive limits

- The Q04 export's appended textual labels were corrected by the researcher: code 1 = female (174,958), code 2 = male (193,332). Counts and numeric codes were unchanged. The source inventory records the corrected file checksum.
- Q11/Q12 are the primary research source for university ownership (113 public, 92 private, total 205). The public Inep registration file contains 113 universities under codes 1–3, 89 under codes 4–5 and three under code 7 (Especial). Q12 places code 7 in the private grouping. Published counts (116 public, 89 private) are consistent with assigning those three to the public grouping; this is an arithmetic reconciliation, not proof of an explicitly documented official rule. No query or count was changed.
- The counts are distinct masked identifiers within the specified query scope. Totals from overlapping categories need not be additive. The course linkage changes the analytical population; Q19–21 do not explicitly require a nonempty CINE label, unlike Q30–31. The STI selection is research-defined. The Q19 and Q21 distributions are separate marginals, not a joint cross-tabulation.
- A record not returned by SEDAP+ is not a zero. Do not infer missing values by subtraction or force overlapping categories to sum to a distinct-person total. Release status must be confirmed before sharing any export or derived output.

## Germany

The script `python/germany/prepare_germany_data.py` reads official Destatis workbooks in `data/germany/source/` and prepares the following six CSVs under `data/germany/aggregated/`, using 2023 and 2025 personnel data:

| Dataset | Destatis table | Content / scope |
| --- | --- | --- |
| academic_personnel_by_institution_type_and_employment_and_sex.csv | 21341-09 | Scientific and artistic personnel by institution type, employment and sex |
| principal_academic_personnel_by_group_and_institution_type_and_sex.csv | 21341-05 | Principal academic personnel by personnel group, institution type and sex |
| university_professors_by_salary_grade_and_sex.csv | 21341-05 | University Professoren by appointment/salary grade and sex |
| professors_by_selected_sti_field_and_sex.csv | 21341-12 | Professoren in research-selected fields, by sex |
| professors_by_selected_sti_broad_field_and_sex.csv | 21341-12 | Aggregates of the selected field rows, not entire official broad fields |
| professor_sti_population_totals.csv | 21341-12 | Overall and selected-STI counts and sex breakdown, preserving published institution grouping |

Three supplied PDF transcriptions in the same folder are described in [germany_pdf_context_transcription.md](germany_pdf_context_transcription.md):

- `institutions_by_type.csv`
- `students_by_institution_type.csv`
- `universities_by_sector.csv`

The G06 and G07 inputs retain the original 2023 figure data. The full source workbooks and the GENESIS export are retained for provenance; refer to [data_sources.md](data_sources.md) for their precise titles and scope.

German Professoren is a specific academic rank rather than a translation-equivalent population of Brazilian docentes. The published field table combines universities with pedagogical and theological institutions; university-only counts are kept separate. Counts are employment cases. See the [Germany inventory](germany_dashboard_inventory.md) for the scope of each source, handling of published sex categories and unavailable intersectional dimensions.

## Comparative datasets

The script `python/comparative/prepare_comparative_data.py` reads national analytical CSVs and checks the existing G08 input. The central comparative reference year is 2023; German 2025 data support within-country exploration, not an unmatched 2023–2025 country comparison.

| Dataset in data/comparative/ | Preparation | Scope |
| --- | --- | --- |
| higher_education_context.csv | Comparative script | 12 rows, six contextual indicators per country; explicit numerator, denominator, unit and source |
| sti_comparison.csv | Comparative script | Two rows, 2023; overall and selected STI populations, female/male counts and shares, percentage-point change |
| rd_expenditure.csv | Documented transcription from MCTI tables 7.1 and 7.2 | 48 country-year rows, 2000–2023 (Brazil and Germany); PPP expenditure and GDP share |

The original `data/comparative/g08_female_representation_in_academia_and_sti.csv` remains directly in that folder for script compatibility. It is not relocated or regenerated.

The comparative data preserve each country's count unit and scope rather than assuming harmonization. In particular, Brazilian and German student counts have different coverage; the comparison uses the specified national professor populations and field selection without imposing an exact correspondence between CINE Brasil and German disciplinary categories. Percentage points are differences between shares, not percent changes. The R&D series provide descriptive economic context, not evidence of a causal relationship.

See [comparative_dashboard_inventory.md](comparative_dashboard_inventory.md) for indicator-level definitions and [brazil_and_comparative_pdf_context.md](brazil_and_comparative_pdf_context.md) for the official PDF references.

## Verification performed on the 28 December 2026 repository snapshot

- The uploaded ZIP passed its integrity check.
- All three data preparation scripts and all eight figure scripts executed successfully in a separate working copy. The figure scripts generated nine PNG files (including a preview) and five PDF files.
- All 31 SQL scripts and eight figure scripts matched the previously supplied versions. All national analytical CSVs and the supplied German source files matched their previously prepared counterparts.
- Of the 31 Brazilian query-output CSVs, 30 matched their earlier byte-level checksums; the remaining one is Q04, whose appended labels were corrected as noted above.
- The comparison outputs were verified in the documented flat comparative folder after the path adjustment. The original source files, figure inputs and repository archive were not modified during this check.

This is a local consistency and execution check, not a certification of the source statistics, disclosure authorization, or a guarantee that a clean SEDAP+ rerun will produce identical released counts. Confirm the final folder layout and release eligibility before the repository is made public.
