"""Prepare reusable German personnel statistics for 2023 and 2025.

Read the two original Destatis workbooks and verify the 2023 national
totals against the GENESIS-Online CSV. Do not modify source files or
the existing g06/g07 chart datasets. The PDF context is handled separately.
Requires openpyxl (pip install openpyxl).
"""
import csv
import io
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data" / "germany" / "source"
AGGREGATED = ROOT / "data" / "germany" / "aggregated"

WORKBOOKS = {
    2023: "statistischer-bericht-hochschulpersonal-2110440237005.xlsx",
    2025: "statistischer-bericht-hochschulpersonal-2110440257005.xlsx",
}
GENESIS = "personal_an_hochschulen-21341-0001_2023.csv"
ACADEMIC = "Wissenschaftliches und künstlerisches Personal"
COMBINED_SCOPE = (
    "Universitäten (einschließlich Pädagogische Hochschulen und Theologische Hochschulen)"
)
INSTITUTION_TYPES = {
    "": "All higher education institutions",
    "Uni": "Universities",
    "Paedagogische_H": "Pedagogical higher education institutions",
    "Theologische_H": "Theological higher education institutions",
    "Kunsthochschulen": "Art and music colleges",
    "Fachhochschulen": "Universities of applied sciences",
    "Verwaltungsfachhochschulen": "Universities of applied administrative sciences",
}
EMPLOYMENT = {
    "Zusammen": "All employment",
    "hauptberuflich": "Principal employment",
    "nebenberuflich": "Secondary employment",
}
PERSONNEL_GROUPS = {
    "Professoren": "Professors (Professoren)",
    "Dozenten und Assistenten": "Lecturers and assistants",
    "Wissenschaftliche und künstlerische Mitarbeiter": "Scientific and artistic employees",
    "Lehrkräfte für besondere Aufgaben": "Teaching staff with specific duties",
}

# Exact German labels are retained alongside the English display labels.
# One row covers physics and astronomy together in the source workbooks.
SELECTED_FIELDS = {
    "Mathematik, Naturwissenschaften": {
        "Mathematik, Naturwissenschaften allgemein": "Mathematics and natural sciences (general)",
        "Mathematik": "Mathematics",
        "Physik, Astronomie": "Physics and astronomy",
        "Chemie": "Chemistry",
        "Geowissenschaften (ohne Geographie)": "Geosciences (excluding geography)",
    },
    "Ingenieurwissenschaften": {
        "Wirtschaftsingenieurwesen mit ingenieurwissenschaftlichem Schwerpunkt":
            "Industrial engineering and management (engineering focus)",
        "Bergbau, Hüttenwesen": "Mining and metallurgy",
        "Maschinenbau/Verfahrenstechnik": "Mechanical and process engineering",
        "Elektrotechnik und Informationstechnik": "Electrical and information engineering",
        "Verkehrstechnik, Nautik": "Transport engineering and nautical science",
        "Bauingenieurwesen": "Civil engineering",
        "Vermessungswesen": "Surveying",
        "Informatik": "Computer science",
        "Materialwissenschaft und Werkstofftechnik": "Materials science and engineering",
    },
}
BROAD_FIELDS = {
    "Mathematik, Naturwissenschaften": "Mathematics and natural sciences",
    "Ingenieurwissenschaften": "Engineering",
}


def check(actual, expected, description):
    if actual != expected:
        raise ValueError(f"{description}: expected {expected}, got {actual}")


def read_table(workbook, table):
    """Read the structured worksheet without editing the source workbook."""
    rows = workbook[f"csv-21341-{table}"].values
    header = next(rows)
    return [dict(zip(header, row)) for row in rows if row[0] is not None]


def unique_row(rows, description, **filters):
    selected = [row for row in rows if all(row.get(k) == v for k, v in filters.items())]
    check(len(selected), 1, description)
    return selected[0]


def counts(row, prefix):
    """Keep nonnumeric source symbols distinct from zero and do not impute."""
    result = {}
    for label, suffix in (("total", "insgesamt"), ("female", "weiblich"), ("male", "maennlich")):
        value = row[f"{prefix}_{suffix}"]
        if isinstance(value, (int, float)) and value >= 0 and int(value) == value:
            result[f"{label}_count"] = int(value)
            result[f"{label}_status"] = "reported"
        else:
            result[f"{label}_count"] = ""
            result[f"{label}_status"] = (
                f"source_symbol:{value}" if value is not None else "not_returned"
            )
    if all(isinstance(result[f"{k}_count"], int) for k in ("total", "female", "male")):
        check(result["female_count"] + result["male_count"], result["total_count"],
              "Reported sex counts")
    return result


def count_tuple(row):
    return tuple(row[f"{key}_count"] for key in ("total", "female", "male"))


def summed_counts(rows):
    """Sum only the explicitly selected field rows; do not infer missing cells."""
    if any(not isinstance(r[f"{kind}_count"], int) for r in rows
           for kind in ("total", "female", "male")):
        raise ValueError("Selected field count unavailable; do not reconstruct.")
    result = {}
    for kind in ("total", "female", "male"):
        result[f"{kind}_count"] = sum(r[f"{kind}_count"] for r in rows)
        result[f"{kind}_status"] = "reported_selected_field_sum"
    check(result["female_count"] + result["male_count"], result["total_count"],
          "Selected field total")
    return result


def provenance(year, table, **fields):
    return {
        "year": year, **fields,
        "source_id": f"DE_PERSONNEL_{year}_{table}",
        "source_file": WORKBOOKS[year],
        "source_table": f"21341-{table}",
    }


def institution_prefix(code):
    return f"Personal_{code}" if code else "Personal"


def grade_label(original):
    """Select non-overlapping salary/appointment titles from table 05."""
    if original.startswith("C4 und"):
        return "C4"
    if original.startswith("C3 und"):
        return "C3"
    if original.startswith("C2 und") and "auf Dauer" in original:
        return "C2 - permanent"
    if original.startswith("C2 und") and "auf Zeit" in original:
        return "C2 - temporary"
    if original in ("W2", "W3"):
        return original
    if original == "Juniorprofessoren":
        return "Junior professors"
    if original == "Gastprofessoren (hauptberuflich)":
        return "Visiting professors"
    # Do not double-count "darunter" subsets or totals.
    return None


def verify_genesis(academic_rows, personnel_rows):
    """Verify national 2023 rows against the separate original GENESIS export."""
    lookup = {}
    with (SOURCE / GENESIS).open(encoding="utf-8-sig", newline="") as file:
        for row in csv.reader(file, delimiter=";"):
            if len(row) >= 3 and row[1] in ("Insgesamt", "weiblich", "männlich"):
                lookup[(row[0].strip(), row[1])] = int(row[2])
    names = {"All employment": ACADEMIC,
             "Principal employment": "Hauptberufl. wissenschaftl. u. künstler. Personal"}
    national = [r for r in academic_rows if r["year"] == 2023
                and r["institution_type"] == INSTITUTION_TYPES[""]
                and r["employment"] in names]
    check(len(national), 2, "GENESIS employment validation")
    for row in national:
        name = names[row["employment"]]
        check(count_tuple(row), tuple(lookup[(name, sex)] for sex in
              ("Insgesamt", "weiblich", "männlich")), name)
    for row in personnel_rows:
        if row["year"] == 2023 and row["institution_type"] == INSTITUTION_TYPES[""]:
            name = row["personnel_group_de"]
            check(count_tuple(row), tuple(lookup[(name, sex)] for sex in
                  ("Insgesamt", "weiblich", "männlich")), name)


def prepare_datasets():
    academic, personnel, grades, detailed, broad, population = [], [], [], [], [], []

    for year, filename in WORKBOOKS.items():
        workbook = load_workbook(SOURCE / filename, read_only=True, data_only=True)
        try:
            table09 = read_table(workbook, "09")
            table05 = read_table(workbook, "05")
            table12 = read_table(workbook, "12")
        finally:
            workbook.close()

        # DE04–DE05: scientific/artistic personnel by institution type,
        # employment type and sex, at the national level (no regional filter).
        for employment, label in EMPLOYMENT.items():
            row = unique_row(table09, "National academic personnel",
                             Personalart=ACADEMIC, Taetigkeit=employment, Land="Zusammen")
            for inst_code, inst_label in INSTITUTION_TYPES.items():
                academic.append(provenance(year, "09", institution_type=inst_label,
                                employment=label, **counts(row, institution_prefix(inst_code))))

        # DE06–DE08: four principal personnel groups by institution type.
        for group_de, group_en in PERSONNEL_GROUPS.items():
            row = unique_row(table05, "Principal personnel group", Personalart=ACADEMIC,
                             Taetigkeit="hauptberuflich", Personalgruppe=group_de,
                             Dienstbezeichnung="Zusammen")
            for inst_code, inst_label in INSTITUTION_TYPES.items():
                personnel.append(provenance(year, "05", institution_type=inst_label,
                                 personnel_group=group_en, personnel_group_de=group_de,
                                 **counts(row, institution_prefix(inst_code))))

        # DE09: salary/appointment categories at universities only.
        professor_rows = [r for r in table05 if r["Personalart"] == ACADEMIC
                          and r["Taetigkeit"] == "hauptberuflich"
                          and r["Personalgruppe"] == "Professoren"]
        current_grades = []
        for row in professor_rows:
            label = grade_label(row["Dienstbezeichnung"])
            if label:
                current_grades.append(provenance(
                    year, "05", institution_type="Universities", salary_grade=label,
                    designation_de=row["Dienstbezeichnung"], **counts(row, "Personal_Uni")))
        check(len(current_grades), 8, "Selected university salary and appointment categories")
        check(len({r["salary_grade"] for r in current_grades}), 8, "Distinct salary categories")
        university_total = unique_row(
            professor_rows, "University professor total", Dienstbezeichnung="Zusammen")
        check(count_tuple(summed_counts(current_grades)),
              count_tuple(counts(university_total, "Personal_Uni")),
              "University salary/appointment total")
        grades.extend(current_grades)

        # DE10–DE14: field breakdown is available only for the combined
        # university + pedagogical + theological institution universe.
        ref = unique_row(table12, "Combined all-fields reference population",
                         Hochschulart=COMBINED_SCOPE, Faechergruppe="Zusammen",
                         Lehr_und_Forschungsbereich="Zusammen")
        ref_counts = counts(ref, "Personal_WiKue_hauptberuflich_Professoren")
        scope_label = "Universities + pedagogical + theological higher education institutions"
        current_detailed = []
        for group_de, fields in SELECTED_FIELDS.items():
            current_group = []
            for field_de, field_en in fields.items():
                row = unique_row(table12, f"Selected field: {field_de}",
                                 Hochschulart=COMBINED_SCOPE, Faechergruppe=group_de,
                                 Lehr_und_Forschungsbereich=field_de)
                current_group.append(provenance(
                    year, "12", institution_scope=scope_label,
                    broad_field=BROAD_FIELDS[group_de], field=field_en, field_de=field_de,
                    **counts(row, "Personal_WiKue_hauptberuflich_Professoren")))
            current_detailed.extend(current_group)
            broad.append(provenance(
                year, "12", institution_scope=scope_label,
                broad_field=BROAD_FIELDS[group_de], broad_field_de=group_de,
                **summed_counts(current_group)))
        check(len(current_detailed), 14, "Selected STI source fields")
        detailed.extend(current_detailed)
        sti_counts = summed_counts(current_detailed)
        # Integrity checks against the audited research totals, never used as inputs.
        expected = {2023: ((26855, 7857, 18998), (7606, 1310, 6296)),
                    2025: ((26972, 8343, 18629), (7678, 1449, 6229))}
        check(count_tuple(ref_counts), expected[year][0], f"{year} reference population")
        check(count_tuple(sti_counts), expected[year][1], f"{year} selected STI population")
        population.extend([
            provenance(year, "12", institution_scope=scope_label, scope="all_fields",
                       **ref_counts),
            provenance(year, "12", institution_scope=scope_label, scope="selected_sti_fields",
                       **sti_counts),
        ])

    verify_genesis(academic, personnel)
    return {
        "academic_personnel_by_institution_type_and_employment_and_sex.csv": academic,
        "principal_academic_personnel_by_group_and_institution_type_and_sex.csv": personnel,
        "university_professors_by_salary_grade_and_sex.csv": grades,
        "professors_by_selected_sti_field_and_sex.csv": detailed,
        "professors_by_selected_sti_broad_field_and_sex.csv": broad,
        "professor_sti_population_totals.csv": population,
    }


def render(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def main():
    datasets = prepare_datasets()
    outputs = {AGGREGATED / name: render(rows) for name, rows in datasets.items()}
    # Validate all existing outputs before writing any files.
    for path, content in outputs.items():
        if path.exists() and path.read_text(encoding="utf-8-sig") != content:
            raise FileExistsError(f"Existing output differs: {path}. Review before replacing.")

    AGGREGATED.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        if not path.exists():
            path.write_text(content, encoding="utf-8", newline="")
        print(f"Prepared {path.relative_to(ROOT)}")
    print(f"Validation complete: {len(outputs)} analytical CSVs (2023 and 2025).")
    print("Existing g06/g07 figure inputs and source files are unchanged.")


if __name__ == "__main__":
    main()
