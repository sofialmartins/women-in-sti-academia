# SQL inventory — Brazil

Source: Brazilian Higher Education Census 2023, Inep / SEDAP+ (BigQuery).
This set contains the 31 post-audit queries supplied by the researcher, in the original order.

## Organization

Each file contains the primary SQL statement from one notebook cell. English file names and titles were added. Original SQL aliases, filters, field classifications, joins and in-statement comments were retained. Missing terminal semicolons were added. Recorded query outputs and notebook notes outside executable statements were not copied. The original notebook remains unchanged.

Query 02 also contained an unsuccessful alternative query using DISTINCT on the professor-code field; that attempt remains documented in the original notebook, not in the executable collection. Query 02 counts non-null codes, not distinct codes.

## Query index

| ID | File | Purpose |
| --- | --- | --- |
| 01 | [01_distinct_professor_identifiers.sql](../sql/brazil/01_distinct_professor_identifiers.sql) | Count distinct masked professor identifiers |
| 02 | [02_professor_code_count.sql](../sql/brazil/02_professor_code_count.sql) | Count non-null professor codes (not distinct) |
| 03 | [03_active_professors.sql](../sql/brazil/03_active_professors.sql) | Count active professors |
| 04 | [04_active_professors_by_sex.sql](../sql/brazil/04_active_professors_by_sex.sql) | Count active professors by sex |
| 05 | [05_active_university_professors.sql](../sql/brazil/05_active_university_professors.sql) | Count active university professors |
| 06 | [06_active_professors_by_institution_type_and_sex.sql](../sql/brazil/06_active_professors_by_institution_type_and_sex.sql) | Count active professors by institution type and sex |
| 07 | [07_institutions_by_type.sql](../sql/brazil/07_institutions_by_type.sql) | Count higher education institutions by type |
| 08 | [08_active_public_university_professors.sql](../sql/brazil/08_active_public_university_professors.sql) | Count active public university professors |
| 09 | [09_active_private_university_professors.sql](../sql/brazil/09_active_private_university_professors.sql) | Count active private university professors |
| 10 | [10_university_professor_total_check.sql](../sql/brazil/10_university_professor_total_check.sql) | Cross-check distinct active university professors |
| 11 | [11_public_universities.sql](../sql/brazil/11_public_universities.sql) | Count public universities |
| 12 | [12_private_universities.sql](../sql/brazil/12_private_universities.sql) | Count private universities |
| 13 | [13_professors_by_employment_status.sql](../sql/brazil/13_professors_by_employment_status.sql) | Count professors by recorded employment status |
| 14 | [14_university_professors_by_sex.sql](../sql/brazil/14_university_professors_by_sex.sql) | Count active university professors by sex |
| 15 | [15_university_professors_by_sector_and_sex.sql](../sql/brazil/15_university_professors_by_sector_and_sex.sql) | Count active university professors by sector and sex |
| 16 | [16_sti_university_professors_by_sex.sql](../sql/brazil/16_sti_university_professors_by_sex.sql) | Count active university professors in selected STI fields by sex |
| 17 | [17_sti_university_professor_total.sql](../sql/brazil/17_sti_university_professor_total.sql) | Count distinct active university professors in selected STI fields |
| 18 | [18_sti_university_professors_by_sector.sql](../sql/brazil/18_sti_university_professors_by_sector.sql) | Count active university professors in selected STI fields by sector |
| 19 | [19_course_linked_university_professors_by_sex.sql](../sql/brazil/19_course_linked_university_professors_by_sex.sql) | Count active course-linked university professors by sex |
| 20 | [20_course_linked_university_professor_total.sql](../sql/brazil/20_course_linked_university_professor_total.sql) | Count distinct active course-linked university professors |
| 21 | [21_course_linked_university_professors_by_sector.sql](../sql/brazil/21_course_linked_university_professors_by_sector.sql) | Count active course-linked university professors by sector |
| 22 | [22_sti_university_professors_by_sector_and_sex.sql](../sql/brazil/22_sti_university_professors_by_sector_and_sex.sql) | Count active university professors in selected STI fields by sector and sex |
| 23 | [23_professor_race_color_categories.sql](../sql/brazil/23_professor_race_color_categories.sql) | Check recorded race/color categories |
| 24 | [24_sti_university_professors_by_race_color_and_sex.sql](../sql/brazil/24_sti_university_professors_by_race_color_and_sex.sql) | Count active university professors in selected STI fields by race/color and sex |
| 25 | [25_sti_university_professors_by_special_education_status_and_sex.sql](../sql/brazil/25_sti_university_professors_by_special_education_status_and_sex.sql) | Count active university professors in selected STI fields by general special-education indicator and sex |
| 26 | [26_sti_university_professors_by_special_education_category_and_sex.sql](../sql/brazil/26_sti_university_professors_by_special_education_category_and_sex.sql) | Count active university professors with positive special-education records by category and sex |
| 27 | [27_sti_special_education_records_by_race_color_and_sex.sql](../sql/brazil/27_sti_special_education_records_by_race_color_and_sex.sql) | Count active university professors with positive special-education records by race/color and sex |
| 28 | [28_sti_university_professors_by_cine_field_and_sex.sql](../sql/brazil/28_sti_university_professors_by_cine_field_and_sex.sql) | Count active university professors in selected STI fields by broad CINE field and sex |
| 29 | [29_sti_professors_by_institution_type_and_sex.sql](../sql/brazil/29_sti_professors_by_institution_type_and_sex.sql) | Count active professors in selected STI fields by institution type and sex |
| 30 | [30_cine_identifiable_professor_total.sql](../sql/brazil/30_cine_identifiable_professor_total.sql) | Count active professors linked to courses with nonempty CINE codes |
| 31 | [31_cine_identifiable_professors_by_institution_type_and_sex.sql](../sql/brazil/31_cine_identifiable_professors_by_institution_type_and_sex.sql) | Count active professors linked to courses with nonempty CINE codes by institution type and sex |

## Methodological and access notes

- In the Brazilian context, “professor” refers to the census category of higher education teaching staff (docentes), not necessarily the institutional rank of Professor in Germany.

- STI means Science, Technology and Innovation. The selected CINE Brasil fields are the researcher-defined analytical scope, not an exhaustive classification of STI.
- DISTINCT counts of masked professor identifiers represent distinct identifiers within each query or group, not necessarily employment links. Group-level sums should not be assumed to be globally deduplicated.
- Administrative-sector classifications were retained as supplied: some queries include code 6 in the private category, whereas others omit it. The researcher reported that the residual category was not returned in the previously audited cut. This does not establish its absence in other cuts.
- Queries 19–21 identify course-linked university professors via joins, without an explicit nonempty CINE filter; queries 30–31 explicitly require non-null, nonempty CINE labels. The original distinction is retained.
- Query 27 groups by race/color and sex among general special-education indicator-positive records; it does not break down specific special-education categories.
- These scripts require authorized access to the SEDAP+ BigQuery environment and the corresponding tables. They were checked against the notebook but not executed against the underlying databases.
- This package contains SQL statements, not query results or protected microdata. Review the applicable access and disclosure conditions before uploading the queries or documentation to GitHub (even a private repository). Do not upload restricted results, credentials, personal identifiers or protected data.
