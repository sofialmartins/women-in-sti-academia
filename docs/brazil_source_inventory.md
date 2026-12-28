# Brazilian query-output inventory

These 31 CSV files are the aggregate query results supplied by the researcher. File names have been changed to match the corresponding SQL scripts. The 31 exports are stored under data/brazil/source/sedap+_csv. Thirty are byte-for-byte identical to the originally supplied exports. The researcher corrected the inverted appended sex labels in Q04; its numeric counts and original codes remain unchanged. Its updated checksum is recorded below. They are not protected microdata. Publication is limited to outputs released under SEDAP+ rules; individual release status has not been independently verified.

## File correspondence

| Query | Original file name | CSV in source folder | SHA-256 |
| --- | --- | --- | --- |
| 01 | 1. QTD_TOTAL_CPFS.csv | [`01_distinct_professor_identifiers.csv`](../data/brazil/source/sedap+_csv/01_distinct_professor_identifiers.csv) | `163e2ffa929a186e22ef61dfc649cd4d0336d12c587e78949e64b9ed50654909` |
| 02 | 2. QTD_TOTAL_DOCENTES.csv | [`02_professor_code_count.csv`](../data/brazil/source/sedap+_csv/02_professor_code_count.csv) | `06bf065c6f7aa5ce733885a11b5dda4fe4ee2b20e59d97caec6ebae3e84e501d` |
| 03 | 3. QTD_DOCENTES (EM EXERCÍCIO).csv | [`03_active_professors.csv`](../data/brazil/source/sedap+_csv/03_active_professors.csv) | `b61275e8f4d134819d69af582edee98a312c7540d7538cad9c7abe6a398cacbf` |
| 04 | 4. QTD_DOCENTES (SEXO).csv | [`04_active_professors_by_sex.csv`](../data/brazil/source/sedap+_csv/04_active_professors_by_sex.csv) | `b898f8abad6c2a48d32be5a0176fab90d57bc173b6e929d336d42fbc35c82f41` |
| 05 | 5. QTD_DOCENTES (ORGANIZAÇÃO ACADÊMICA).csv | [`05_active_university_professors.csv`](../data/brazil/source/sedap+_csv/05_active_university_professors.csv) | `4bea4635d509cfdf4f578da33e757503a379b395067081502b05390a63ca31eb` |
| 06 | 6. QTD_DOCENTES (SEXO, ORGANIZAÇÃO ACADÊMICA).csv | [`06_active_professors_by_institution_type_and_sex.csv`](../data/brazil/source/sedap+_csv/06_active_professors_by_institution_type_and_sex.csv) | `da7ac5524c1bff4f64e3630c1316c9efe30a6f1677aa3cc3098a21d345291e96` |
| 07 | 7. QTD_INSTITUIÇÕES (ORGANIZAÇÃO ACADÊMICA).csv | [`07_institutions_by_type.csv`](../data/brazil/source/sedap+_csv/07_institutions_by_type.csv) | `b9abfd759f202572012d3b0265f2c734abbbfa1af9c6c8ac006ac383958077c5` |
| 08 | 8. DOCENTES EM EXERCÍCIO NA PÚBLICA.csv | [`08_active_public_university_professors.csv`](../data/brazil/source/sedap+_csv/08_active_public_university_professors.csv) | `8e0f559438d61a5f526efc01e65d965ff849f912cdf8b38935f2283094f33970` |
| 09 | 9. DOCENTES EM EXERCÍCIO NA PRIVADA.csv | [`09_active_private_university_professors.csv`](../data/brazil/source/sedap+_csv/09_active_private_university_professors.csv) | `e471bb87a69e468ecead7fca4bc4d258ec1c019f0a361a34d7e2257621d82b4c` |
| 10 | 10. CHECK DO TOTAL DE DOCENTES NA UNIVERSIDADE.csv | [`10_university_professor_total_check.csv`](../data/brazil/source/sedap+_csv/10_university_professor_total_check.csv) | `295ba962f65af9f29099ad26ad4ba8562ba04d7d3b0ec65ce0ef30e8ee585bde` |
| 11 | 11. Nº UNI PÚBLICAS.csv | [`11_public_universities.csv`](../data/brazil/source/sedap+_csv/11_public_universities.csv) | `8ec197a6fba4f0614e059e8961e7a99a07ec208b10385ef966fae0496dd59c13` |
| 12 | 12. Nº UNI PRIVADAS.csv | [`12_private_universities.csv`](../data/brazil/source/sedap+_csv/12_private_universities.csv) | `014cbb4156d0650130eec65d741f63addc13904c16d062810f6921158231c270` |
| 13 | 13. SITUAÇÃO DOCENTES.csv | [`13_professors_by_employment_status.csv`](../data/brazil/source/sedap+_csv/13_professors_by_employment_status.csv) | `884d0c19e64bc10509e250cc6b764ab9c9726783c94932cfdfcf00c9194edd63` |
| 14 | 14. Nº DOCENTES EM UNIVERSIDADES, POR SEXO (TODAS AS REDES).csv | [`14_university_professors_by_sex.csv`](../data/brazil/source/sedap+_csv/14_university_professors_by_sex.csv) | `cd7e69bf6031f7a0c5d9c28a3327a750be690ad873d4fb68bde377a081e65760` |
| 15 | 15. Nº DOCENTES EM UNIVERSIDADES, POR SEXO E REDE.csv | [`15_university_professors_by_sector_and_sex.csv`](../data/brazil/source/sedap+_csv/15_university_professors_by_sector_and_sex.csv) | `f1efa2c27ad45ccbc18f51f2865afa63eb5f5954bd586cda36217daefea12013` |
| 16 | C16.csv | [`16_sti_university_professors_by_sex.csv`](../data/brazil/source/sedap+_csv/16_sti_university_professors_by_sex.csv) | `0acd49f67c98b31c401fbac644410b25dcc90f88eb5e3a859e7ddad946523c50` |
| 17 | C17.csv | [`17_sti_university_professor_total.csv`](../data/brazil/source/sedap+_csv/17_sti_university_professor_total.csv) | `96fc92f7e47dc73e8e0ecf038b372b6f9a771670620e5b26f104056cb5a87b86` |
| 18 | C18.csv | [`18_sti_university_professors_by_sector.csv`](../data/brazil/source/sedap+_csv/18_sti_university_professors_by_sector.csv) | `01a8ac609d53625f998cd01ce4e05207987d193326f7c427e92efdf871e56e72` |
| 19 | 19. DOCENTES COM CINE EM UNIVERSIDADES, POR SEXO.csv | [`19_course_linked_university_professors_by_sex.csv`](../data/brazil/source/sedap+_csv/19_course_linked_university_professors_by_sex.csv) | `cf524bd61984e372c92bcd20fd8bf4fa24f93e63b1e0c2762aeee2bb43d14a1c` |
| 20 | 20. TOTAL COM CINE.csv | [`20_course_linked_university_professor_total.csv`](../data/brazil/source/sedap+_csv/20_course_linked_university_professor_total.csv) | `3f09c520db78e3725c3f045849674ff546a5d0eaf67c315700f645525bcd3366` |
| 21 | 21. TOTAL DE CINE, POR REDE.csv | [`21_course_linked_university_professors_by_sector.csv`](../data/brazil/source/sedap+_csv/21_course_linked_university_professors_by_sector.csv) | `ae29e30ad6f34c3074ef2bc9fffbc6b513e55b86316d01a62401bc155c214413` |
| 22 | C22.csv | [`22_sti_university_professors_by_sector_and_sex.csv`](../data/brazil/source/sedap+_csv/22_sti_university_professors_by_sector_and_sex.csv) | `6350bbef59b244683eccf743cedbf48ea573ffbefbc3514040aa78be95852267` |
| 23 | 23. CONSULTA RAÇA.csv | [`23_professor_race_color_categories.csv`](../data/brazil/source/sedap+_csv/23_professor_race_color_categories.csv) | `de61ed2a1b557f1bb9756c683d071b74301d786465473df9fe565dcc121a7ed6` |
| 24 | C24.csv | [`24_sti_university_professors_by_race_color_and_sex.csv`](../data/brazil/source/sedap+_csv/24_sti_university_professors_by_race_color_and_sex.csv) | `6d05403ed5b1782c239c15037f3bee85e8fce629e0d593956905ef801d755bf1` |
| 25 | C25.csv | [`25_sti_university_professors_by_special_education_status_and_sex.csv`](../data/brazil/source/sedap+_csv/25_sti_university_professors_by_special_education_status_and_sex.csv) | `7d9d24746ef541823889d19f927d27a58f5c044675662840ef18221ae9a40275` |
| 26 | C26.csv | [`26_sti_university_professors_by_special_education_category_and_sex.csv`](../data/brazil/source/sedap+_csv/26_sti_university_professors_by_special_education_category_and_sex.csv) | `4e19e2b796d555f81e2722e45f6205f9b5ce084340b5bd8b575ff246046666e1` |
| 27 | C27.csv | [`27_sti_special_education_records_by_race_color_and_sex.csv`](../data/brazil/source/sedap+_csv/27_sti_special_education_records_by_race_color_and_sex.csv) | `0f27b420237ff3d94a0361b39bb6e2c879073d220d2aafeb24d2a168ee2d27f6` |
| 28 | C28.csv | [`28_sti_university_professors_by_cine_field_and_sex.csv`](../data/brazil/source/sedap+_csv/28_sti_university_professors_by_cine_field_and_sex.csv) | `29be94d8bc7b05683efda2c1c785174432e21d9c914907eb16bde875898dfdd6` |
| 29 | C29.csv | [`29_sti_professors_by_institution_type_and_sex.csv`](../data/brazil/source/sedap+_csv/29_sti_professors_by_institution_type_and_sex.csv) | `1db7d9d4987244294cdde08d2ae0da47887fde33cb49d4ae6b070b362702cd24` |
| 30 | C30.csv | [`30_cine_identifiable_professor_total.csv`](../data/brazil/source/sedap+_csv/30_cine_identifiable_professor_total.csv) | `6a90bb0287bd53e3356a2ce75bcf7fd0ed8b9f3c656bfff1c1f79f44f3b6b33f` |
| 31 | C31.csv | [`31_cine_identifiable_professors_by_institution_type_and_sex.csv`](../data/brazil/source/sedap+_csv/31_cine_identifiable_professors_by_institution_type_and_sex.csv) | `9480a351cdb38aa69359b6c5650e9bbb4aa57a5093855834b16727f4846c6f2b` |

## Verification against the figure inputs

- G01: sector counts match query 22; overall counts match queries 16–17.
- G02: broad-field counts match query 28; overall counts match query 16.
- G03: all race/color and sex counts match query 24.
- G04: all returned counts and non-returned categories match query 27; reference total matches query 25. No missing value was inferred.
- G05: every institution-type count matches queries 29 and 31; overall course-linked total matches query 30.
- G08 (Brazil): female counts and denominators match queries 16–17 and 19–20.

The German figures were not part of this verification. These checks use the supplied CSVs; the queries were not rerun.

## Source-format notes

- Query 04 contains an extra semicolon-delimited annotation of sex labels that is inverted relative to the numeric code mapping used in the supplied SQL and confirmed by query 16 (1 = Feminino, 2 = Masculino). The researcher corrected the appended annotations in the repository copy (1 = FEMININO, 2 = MASCULINO); the released numeric counts are unchanged. The original earlier export remains archived separately. The preparation script uses the numeric codes.
- Queries 06, 15 and 29 contain data rows wrapped inside a single quoted CSV field (nested quoting), although their headers have multiple columns. Query 04 also mixes delimiters and nested quoting. These supplied exports are preserved unchanged; a normal single-pass CSV reader may not parse them as intended. Verification decoded the nested rows in memory only. A cleaned or translated version must be kept separately, never overwrite the source.
- The absence of rows in a released query output is not necessarily a numeric zero. Do not reconstruct absent or suppressed counts.

## Citation

Inep, Censo da Educação Superior 2023, SEDAP+ (<https://plataformasedap.inep.gov.br/>). See the data_sources.md and sql_inventory.md documents for scope, access and methodological notes.
