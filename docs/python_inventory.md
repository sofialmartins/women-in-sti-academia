# Python figure inventory

Eight visualization scripts, extracted from the latest notebook supplied by the researcher. Figure identifiers were reassigned to follow the geographic sequence: Brazil (G01–G05), Germany (G06–G07), comparative (G08). Original notebook G01–G04 stay unchanged; original G06 becomes G05; the first G7 becomes G06, the second G7 becomes G07; original comparative G05 becomes G08. The original notebook is not modified.

Scripts read the matching aggregate CSV files under data/. The original numerical data, calculations, assertions, visual settings and export formats (PNG, PDF where present) were retained. Chart labels and number punctuation were translated into English. Outputs are directed to the repository’s figures/<group> folder and use descriptive English filenames. The G06 low-resolution preview is retained. Automatic image viewer launches were removed; open the generated file from the figures folder. No aggregation from raw data is performed by the scripts. The aggregate input values are now external to the scripts. The fixed 2023 assertions are integrity checks against the original notebook totals, not input data. See data_sources.md and category_labels.md for the source register and label crosswalk.

## Figure index

| ID | Script | Source |
| --- | --- | --- |
| G01 | [`g01_sti_professors_by_sector.py`](../python/brazil/g01_sti_professors_by_sector.py) | Inep / SEDAP+, Higher Education Census 2023 |
| G02 | [`g02_sti_professors_by_cine_field_and_sex.py`](../python/brazil/g02_sti_professors_by_cine_field_and_sex.py) | Inep / SEDAP+, Higher Education Census 2023 |
| G03 | [`g03_sti_professors_by_race_color_and_sex.py`](../python/brazil/g03_sti_professors_by_race_color_and_sex.py) | Inep / SEDAP+, Higher Education Census 2023 |
| G04 | [`g04_sti_special_education_records_by_race_color_and_sex.py`](../python/brazil/g04_sti_special_education_records_by_race_color_and_sex.py) | Inep / SEDAP+, Higher Education Census 2023 |
| G05 | [`g05_professors_by_institution_type_and_sex.py`](../python/brazil/g05_professors_by_institution_type_and_sex.py) | Inep / SEDAP+, Higher Education Census 2023 |
| G06 | [`g06_professors_by_salary_grade_and_sex.py`](../python/germany/g06_professors_by_salary_grade_and_sex.py) | Destatis 2024, table 21341-05 |
| G07 | [`g07_professors_overall_and_sti_by_sex.py`](../python/germany/g07_professors_overall_and_sti_by_sex.py) | Destatis 2024, table 21341-12 |
| G08 | [`g08_female_representation_in_academia_and_sti.py`](../python/comparative/g08_female_representation_in_academia_and_sti.py) | Inep / SEDAP+, Higher Education Census 2023; Destatis 2024, table 21341-12 |

## Data preparation scripts

The three additional scripts prepare reusable Brazil, Germany and comparative datasets. See [data preparation](data_preparation.md). They are separate from the eight standalone dissertation figure scripts and preserve the figure inputs.

## Run locally

Install numpy, pandas, matplotlib and openpyxl in the active Python environment (see requirements.txt). Run each .py script from any working directory, after placing the Python scripts and corresponding CSV inputs in the documented repository layout. The scripts locate their matching CSVs relative to the repository root. The output folder is created automatically. Times New Roman is preferred in the original figures; rendering may differ on systems without this font.

## Data and disclosure

In the Brazilian context, “professor” denotes higher education teaching staff (docentes), not necessarily the specific German rank Professor/in. The scripts for Brazil and the comparison load aggregate results from the provided CSVs. Use only results released by SEDAP+ and include source and access information, following the platform’s guidance. Missing or suppressed entries in G04 remain marked as not returned; they are not converted to zero. Review the inputs and sources before publishing the scripts or resulting figures, including the treatment of overlapping groups and institutional scope.

Source information: https://plataformasedap.inep.gov.br/ and https://www.destatis.de/ .
## Local verification

After the CSV refactor and translation, all eight scripts executed successfully in non-interactive mode using Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, and Matplotlib 3.10.8. All expected PNG/PDF files were produced and the English charts were visually reviewed. The original notebook contains the Portuguese versions. This verifies execution, not the underlying source data. Fonts depend on the local environment.
