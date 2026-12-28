"""Prepare additional reusable Brazilian aggregate datasets (2023).

The original SEDAP+ CSV files must be released aggregate results.
This script reads them without modifying them; the existing g01-g05
figure datasets are preserved. No additional cross-tabulations or
missing/suppressed values are inferred. Run from any working directory.
"""
import csv
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data" / "brazil" / "source" / "sedap+_csv"
AGGREGATED = ROOT / "data" / "brazil" / "aggregated"
YEAR = 2023
SOURCE_ID = "BR_CENSUS_2023"

INSTITUTION_TYPES = {
    "1": "Universities", "2": "University centers", "3": "Colleges",
    "4": "Federal Institutes", "5": "CEFETs",
}
SEX = {"1": "Female", "2": "Male", "Feminino": "Female", "Masculino": "Male"}
SECTOR = {"Pública": "Public sector", "Privada": "Private sector"}
RACE = {
    "0": "Not declared", "1": "White", "2": "Black", "3": "Brown",
    "4": "Yellow", "5": "Indigenous",
}
SPECIAL_STATUS = {"0": "No", "1": "Yes (special education)", "9": "Information unavailable"}
SPECIAL_CATEGORY = {
    "1": "Disability only", "2": "TGD/ASD only",
    "3": "Giftedness only", "4": "Overlapping conditions",
}


def read_query(query):
    """Read the numbered source export, including the known nested CSV formats."""
    matches = sorted(SOURCE.glob(f"{query:02d}_*.csv"))
    if len(matches) != 1:
        raise FileNotFoundError(
            f"Expected one CSV for query {query:02d} in {SOURCE}; found {len(matches)}."
        )
    with matches[0].open(encoding="utf-8-sig", newline="") as file:
        if query == 4:
            # Q04 contains an erroneous appended sex annotation; use the
            # original numeric sex code, confirmed by the other audited queries.
            raw = [next(csv.reader([row[0]])) for row in csv.reader(file, delimiter=";") if row]
        else:
            raw = list(csv.reader(file))
            # Some exported records are nested inside one quoted field.
            raw = [next(csv.reader([row[0]])) if len(row) == 1 and "," in row[0] else row
                   for row in raw if row]
    header, *records = raw
    if not records or any(len(row) != len(header) for row in records):
        raise ValueError(f"Unexpected CSV structure in {matches[0].name}")
    return [dict(zip(header, row)) for row in records]


def count(value):
    number = int(value)
    if number < 0:
        raise ValueError(f"Negative count: {number}")
    return number


def one(query, column):
    rows = read_query(query)
    if len(rows) != 1:
        raise ValueError(f"Query {query:02d} must contain one total.")
    return count(rows[0][column])


def code(value):
    return value.split(" - ", 1)[0].strip()


def check(actual, expected, description):
    if actual != expected:
        raise ValueError(f"{description}: expected {expected}, got {actual}")


def record(query, **fields):
    return {"year": YEAR, **fields, "source_id": SOURCE_ID, "source_query": f"{query:02d}"}


def check_unique(rows, fields, description):
    keys = [tuple(row[field] for field in fields) for row in rows]
    check(len(keys), len(set(keys)), f"{description}: unique categories")


def grouped_totals(rows, key, value):
    totals = {}
    for row in rows:
        category = row[key]
        totals[category] = totals.get(category, 0) + row[value]
    return totals


def render(rows):
    """Render deterministic UTF-8-compatible CSV; retain explicit blank fields."""
    if not rows:
        raise ValueError("Cannot write an empty dataset.")
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def prepare_datasets():
    datasets = {}

    # BR01 — institution types. This output is identical to the pilot version.
    institutions = [
        record(7, institution_type_code=r["COD_ORG_ACADEMICA"],
               institution_type=INSTITUTION_TYPES[r["COD_ORG_ACADEMICA"]],
               institution_count=count(r["QTD_INSTITUICOES"]))
        for r in read_query(7)
    ]
    institutions.sort(key=lambda r: r["institution_type_code"])
    check([r["institution_type_code"] for r in institutions], sorted(INSTITUTION_TYPES),
          "Institution category codes")
    check(sum(r["institution_count"] for r in institutions), 2580, "Audited institution total")
    datasets["institutions_by_type.csv"] = institutions

    # BR02 — universities by ownership, with independently reported totals.
    public_uni = one(11, "qtd_universidades_publicas")
    private_uni = one(12, "qtd_universidades_privadas")
    check(public_uni + private_uni, institutions[0]["institution_count"], "University ownership total")
    datasets["universities_by_sector.csv"] = [
        record(11, sector="Public sector", institution_count=public_uni),
        record(12, sector="Private sector", institution_count=private_uni),
    ]

    # BR04, BR09–BR11 — distinct-person totals with their precise scopes.
    all_recorded = one(1, "QTD_TOTAL_CPFS")
    active = one(3, "QTD_DOCENTES")
    university = one(10, "total_docentes_unicos_exercicio")
    sti = one(17, "QT_DOCENTES_UNICOS")
    course_linked = one(20, "QT_TOTAL_DOCENTES_COM_CINE")
    cine_identifiable = one(30, "QT_DOCENTES_UNICOS")
    # Q02 is a non-null code-count check, not a second distinct-person measure.
    check(one(2, "QTD_TOTAL_DOCENTES"), all_recorded, "Audited code count check")
    datasets["professor_population_totals.csv"] = [
        record(1, population="all_recorded_professors", professor_count=all_recorded),
        record(3, population="active_professors_all_institutions", professor_count=active),
        record(10, population="active_university_professors", professor_count=university),
        record(30, population="active_cine_identifiable_professors_all_institutions",
               professor_count=cine_identifiable),
        record(20, population="active_course_linked_university_professors",
               professor_count=course_linked),
        record(17, population="active_sti_university_professors", professor_count=sti),
    ]

    # BR05 — raw employment-status codes; only code 1 is labelled here.
    employment = [
        record(13, employment_status_code=r["TP_SITUACAO"],
               employment_status="Active" if r["TP_SITUACAO"] == "1" else "",
               professor_count=count(r["QTD_DOCENTES"]))
        for r in read_query(13)
    ]
    check_unique(employment, ["employment_status_code"], "Employment status")
    check(grouped_totals(employment, "employment_status_code", "professor_count")["1"],
          active, "Active employment-status count")
    # Do not infer meanings of codes 2–5 or generally sum distinct-person groups.
    datasets["professors_by_employment_status.csv"] = employment

    # BR06 — all active professors by sex. Q04 numeric code is authoritative.
    active_sex = [
        record(4, sex=SEX[r["TP_SEXO"]], professor_count=count(r["QTD_DOCENTES"]))
        for r in read_query(4)
    ]
    check_unique(active_sex, ["sex"], "Active professor sex")
    check({r["sex"]: r["professor_count"] for r in active_sex},
          {"Female": 174958, "Male": 193332}, "Audited Q04 sex counts")
    check(sum(r["professor_count"] for r in active_sex), active, "Active professor total by sex")
    datasets["active_professors_by_sex.csv"] = active_sex

    # BR07 — active teaching staff at each organization type and sex (Q06).
    org_sex = [
        record(6, institution_type_code=r["COD_ORG_ACADEMICA"],
               institution_type=INSTITUTION_TYPES[r["COD_ORG_ACADEMICA"]],
               sex=SEX[r["NO_SEXO"]], professor_count=count(r["QTD_DOCENTES"]))
        for r in read_query(6)
    ]
    check_unique(org_sex, ["institution_type_code", "sex"], "Organization and sex")
    check(grouped_totals(org_sex, "institution_type_code", "professor_count"),
          {r["TP_ORGANIZACAO_ACADEMICA"]: count(r["QTD_DOCENTES"]) for r in read_query(5)},
          "Organization totals compared with Q05")
    check(grouped_totals([r for r in org_sex if r["institution_type_code"] == "1"],
                         "sex", "professor_count"),
          {SEX[r["TP_SEXO"]]: count(r["qtd_docentes_sexo"]) for r in read_query(14)},
          "University sex counts compared with Q14")
    check(sum(r["professor_count"] for r in org_sex if r["institution_type_code"] == "1"),
          university, "University total")
    datasets["active_professors_by_institution_type_and_sex.csv"] = org_sex

    # BR08 — all active university professors by ownership and sex.
    uni_sector_sex = [
        record(15, sector=SECTOR[r["rede_universidade"]], sex=SEX[r["TP_SEXO"]],
               professor_count=count(r["qtd_docentes"]))
        for r in read_query(15)
    ]
    check_unique(uni_sector_sex, ["sector", "sex"], "University sector and sex")
    check(grouped_totals(uni_sector_sex, "sector", "professor_count"),
          {"Public sector": one(8, "qtd_docentes_publicas_exercicio"),
           "Private sector": one(9, "qtd_docentes_privadas_exercicio")},
          "University sector totals compared with Q08–Q09")
    check(grouped_totals(uni_sector_sex, "sex", "professor_count"),
          {SEX[r["TP_SEXO"]]: count(r["qtd_docentes_sexo"]) for r in read_query(14)},
          "University sex totals compared with Q14")
    datasets["active_university_professors_by_sector_and_sex.csv"] = uni_sector_sex

    # BR10 — Q19 and Q21 are separate marginal distributions, not a joint cut.
    # They use course joins; Q30–31 explicitly require nonempty CINE labels.
    linked_sex = [
        record(19, sex=SEX[r["TP_SEXO"]], professor_count=count(r["QT_DOCENTES_COM_CINE"]))
        for r in read_query(19)
    ]
    linked_sector = [
        record(21, sector=SECTOR[r["REDE_ENSINO"]],
               professor_count=count(r["QT_DOCENTES_COM_CINE"]))
        for r in read_query(21)
    ]
    check_unique(linked_sex, ["sex"], "Course-linked sex")
    check_unique(linked_sector, ["sector"], "Course-linked sector")
    check(sum(r["professor_count"] for r in linked_sex), course_linked, "Course-linked sex total")
    check(sum(r["professor_count"] for r in linked_sector), course_linked, "Course-linked sector total")
    datasets["course_linked_university_professors_by_sex.csv"] = linked_sex
    datasets["course_linked_university_professors_by_sector.csv"] = linked_sector

    # BR15 — recorded race/color categories, no active or STI filter in Q23.
    general_race = [
        record(23, race_color_code=r["TP_COR_RACA"], race_color=RACE[r["TP_COR_RACA"]],
               professor_count=count(r["QT_DOCENTES"]))
        for r in read_query(23)
    ]
    check_unique(general_race, ["race_color_code"], "General race/color")
    datasets["all_recorded_professors_by_race_color.csv"] = general_race

    # BR17 — general special-education indicator; unknown is not "No".
    special_status = [
        record(25, status_code=code(r["DEFICIENCIA"]),
               special_education_status=SPECIAL_STATUS[code(r["DEFICIENCIA"])],
               sex=SEX[code(r["SEXO"])], professor_count=count(r["QT_DOCENTES_CTI"]))
        for r in read_query(25)
    ]
    check_unique(special_status, ["status_code", "sex"], "Special-education status and sex")
    sti_sex = {SEX[r["TP_SEXO"]]: count(r["QT_DOCENTES_UNICOS"]) for r in read_query(16)}
    check(grouped_totals(special_status, "sex", "professor_count"),
          sti_sex, "Special-education status totals compared with Q16")
    check(sum(sti_sex.values()), sti, "STI total")
    datasets["sti_university_professors_by_special_education_status_and_sex.csv"] = special_status

    # BR18 — only returned affirmative category rows; absent cells stay absent.
    # Small counts are reproduced only from the supplied aggregate result.
    special_category = [
        record(26, category_code=code(r["CATEGORIA_EDUCACAO_ESPECIAL"]),
               special_education_category=SPECIAL_CATEGORY[code(r["CATEGORIA_EDUCACAO_ESPECIAL"])],
               sex=SEX[code(r["SEXO"])], professor_count=count(r["QT_DOCENTES_CTI"]))
        for r in read_query(26)
    ]
    check_unique(special_category, ["category_code", "sex"], "Special-education category and sex")
    datasets["sti_university_professors_by_special_education_category_and_sex.csv"] = special_category

    return datasets


def main():
    datasets = prepare_datasets()
    # Validate and render every output before writing any. Never overwrite
    # a differing existing CSV; the already-generated pilot is identical.
    outputs = {AGGREGATED / name: render(rows) for name, rows in datasets.items()}
    for path, content in outputs.items():
        if path.exists() and path.read_text(encoding="utf-8-sig") != content:
            raise FileExistsError(f"Existing output differs: {path}. Review before replacing.")

    AGGREGATED.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        if not path.exists():
            path.write_text(content, encoding="utf-8", newline="")
        print(f"Prepared {path.relative_to(ROOT)}")

    print(f"Validation complete: {len(outputs)} analytical CSVs.")
    print("Existing g01-g05 figure inputs and all source files are unchanged.")


if __name__ == "__main__":
    main()
