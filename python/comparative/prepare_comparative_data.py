"""Prepare reusable Brazil–Germany comparative indicators for 2023.

Read the existing national aggregate datasets, preserving their distinct
statistical universes. The researcher selected SEDAP+ Q11–12 as the primary
Brazilian university-ownership source; the published Inep counts are kept
separately for transparency. Do not overwrite source inputs or the G08 CSV.
The R&D series is an independent, documented PDF transcription.
"""
import csv
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BR = ROOT / "data" / "brazil" / "aggregated"
DE = ROOT / "data" / "germany" / "aggregated"
COMPARATIVE = ROOT / "data" / "comparative"
OUTPUT = COMPARATIVE
YEAR = 2023
SEMESTER = "2023/2024"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def select(rows, **filters):
    matches = [row for row in rows if all(row.get(k) == str(v) for k, v in filters.items())]
    if len(matches) != 1:
        raise ValueError(f"Expected one record matching {filters}, got {len(matches)}.")
    return matches[0]


def get_count(row, field):
    value = int(row[field])
    if value < 0:
        raise ValueError(f"Negative count in {field}: {value}")
    return value


def check(actual, expected, description):
    if actual != expected:
        raise ValueError(f"{description}: expected {expected}, got {actual}")


def pct(numerator, denominator):
    if denominator <= 0 or not 0 <= numerator <= denominator:
        raise ValueError(f"Invalid subset / denominator: {numerator}/{denominator}")
    return 100 * numerator / denominator


def context_row(country, period, indicator, numerator, denominator, numerator_scope,
                denominator_scope, unit, source_id, source_dataset, note=""):
    return {
        "year": YEAR, "country": country, "reference_period": period,
        "indicator": indicator, "numerator": numerator, "denominator": denominator,
        "share_percent": f"{pct(numerator, denominator):.6f}",
        "numerator_scope": numerator_scope, "denominator_scope": denominator_scope,
        "count_unit": unit, "source_id": source_id, "source_dataset": source_dataset,
        "note": note,
    }


def prepare_context():
    rows = []
    # Institution counts: published overall totals and university counts.
    br_inst_path = BR / "institutions_by_type.csv"
    br_inst = read(br_inst_path)
    # Each supplied BR institution code occurs once; these categories sum to
    # the independently checked population of higher education institutions.
    check(len({r["institution_type_code"] for r in br_inst}), 5, "BR institution categories")
    br_total = sum(get_count(r, "institution_count") for r in br_inst)
    br_uni = get_count(select(br_inst, year=YEAR, institution_type_code="1"), "institution_count")
    check(br_total, 2580, "BR institution total")

    de_inst_path = DE / "institutions_by_type.csv"
    de_inst = read(de_inst_path)
    de_total = get_count(select(de_inst, winter_semester=SEMESTER,
                               institution_type_code="all_institutions"), "institution_count")
    de_uni = get_count(select(de_inst, winter_semester=SEMESTER,
                             institution_type_code="universities"), "institution_count")
    check(de_total, 428, "DE institution total")

    for country, period, numerator, denominator, src, path in [
        ("Brazil", "2023", br_uni, br_total, "BR_CENSUS_2023", br_inst_path),
        ("Germany", SEMESTER, de_uni, de_total, "DE_INSTITUTIONS", de_inst_path),
    ]:
        rows.append(context_row(country, period, "university_share_of_institutions",
                    numerator, denominator, "Universities", "All higher education institutions",
                    "Institutions", src, path.relative_to(ROOT).as_posix(),
                    "Institution definitions are country-specific."))

    # University ownership: use the audited SEDAP+ counts, not the separate
    # published Inep table (116 public, 89 private). The cause is unresolved.
    br_ownership_path = BR / "universities_by_sector.csv"
    br_ownership = read(br_ownership_path)
    br_public = get_count(select(br_ownership, year=YEAR, sector="Public sector"), "institution_count")
    br_private = get_count(select(br_ownership, year=YEAR, sector="Private sector"), "institution_count")
    check((br_public, br_private), (113, 92), "Selected SEDAP+ ownership counts")
    check(br_public + br_private, br_uni, "BR ownership total")
    de_ownership_path = DE / "universities_by_sector.csv"
    de_ownership = select(read(de_ownership_path), winter_semester=SEMESTER)
    de_ownership_total = get_count(de_ownership, "university_count")
    de_public = get_count(de_ownership, "public_count")
    de_private = get_count(de_ownership, "private_count_including_denominational")
    check(de_public + de_private, de_ownership_total, "DE ownership total")
    for sector, br_count, de_count in [("public", br_public, de_public),
                                       ("private", br_private, de_private)]:
        rows.append(context_row("Brazil", "2023", f"{sector}_university_share",
                    br_count, br_uni, f"{sector.title()} universities", "Universities",
                    "Institutions", "BR_CENSUS_2023", br_ownership_path.relative_to(ROOT).as_posix(),
                    "Primary SEDAP+ Q11–12; published Inep counts differ (116 public, 89 private)."))
        rows.append(context_row("Germany", SEMESTER, f"{sector}_university_share",
                    de_count, de_ownership_total, f"{sector.title()} universities", "Universities",
                    "Institutions", "DE_OWNERSHIP", de_ownership_path.relative_to(ROOT).as_posix(),
                    "Private includes denominational institutions; public is total minus private."))

    # University concentration of enrollments/students: not equivalent levels
    # of study or necessarily the same statistical unit.
    br_students_path = BR / "undergraduate_enrollments_by_institution_type_and_sector.csv"
    br_students = read(br_students_path)
    br_enrolled = get_count(select(br_students, year=YEAR, institution_type_code="all",
                                  sector="Total"), "enrollment_count")
    br_uni_enrolled = get_count(select(br_students, year=YEAR, institution_type_code="1",
                                      sector="Total"), "enrollment_count")
    rows.append(context_row("Brazil", "2023", "university_share_of_student_population",
                br_uni_enrolled, br_enrolled, "Undergraduate enrollments at universities",
                "All higher education undergraduate enrollments", "Undergraduate enrollments",
                "BR_CENSUS_REPORT_2023", br_students_path.relative_to(ROOT).as_posix(),
                "Enrollments are not necessarily unique people. Undergraduate level only."))
    de_students_path = DE / "students_by_institution_type.csv"
    de_students = read(de_students_path)
    de_enrolled = get_count(select(de_students, winter_semester=SEMESTER,
                                  institution_type_code="all_institutions"), "student_count")
    de_uni_enrolled = get_count(select(de_students, winter_semester=SEMESTER,
                                      institution_type_code="universities"), "student_count")
    rows.append(context_row("Germany", SEMESTER, "university_share_of_student_population",
                de_uni_enrolled, de_enrolled, "Students at universities",
                "Students at all higher education institutions", "Students",
                "DE_STUDENTS", de_students_path.relative_to(ROOT).as_posix(),
                "Includes higher education students across levels, not undergraduate-only."))

    # Contextual concentration of the academic workforce; German principal
    # scientific/artistic staff is intentionally broader than Professoren.
    br_pop_path = BR / "professor_population_totals.csv"
    br_pop = read(br_pop_path)
    br_staff = get_count(select(br_pop, year=YEAR,
                               population="active_professors_all_institutions"), "professor_count")
    br_uni_staff = get_count(select(br_pop, year=YEAR,
                                   population="active_university_professors"), "professor_count")
    rows.append(context_row("Brazil", "2023", "university_share_of_academic_workforce",
                br_uni_staff, br_staff, "Active university professors", "All active professors",
                "Distinct masked person identifiers", "BR_CENSUS_2023",
                br_pop_path.relative_to(ROOT).as_posix(),
                "Census teaching-staff category; distinct counts within each query."))
    de_staff_path = DE / "academic_personnel_by_institution_type_and_employment_and_sex.csv"
    de_staff = read(de_staff_path)
    de_all_staff = get_count(select(de_staff, year=YEAR,
                                   institution_type="All higher education institutions",
                                   employment="Principal employment"), "total_count")
    de_uni_staff = get_count(select(de_staff, year=YEAR, institution_type="Universities",
                                   employment="Principal employment"), "total_count")
    rows.append(context_row("Germany", "2023", "university_share_of_academic_workforce",
                de_uni_staff, de_all_staff, "Principal scientific/artistic personnel at universities",
                "All principal scientific/artistic personnel", "Employment cases",
                "DE_PERSONNEL_2023_09", de_staff_path.relative_to(ROOT).as_posix(),
                "Broader personnel category than Professoren."))

    # All-field university-only female representation: these populations have
    # different occupation definitions and are NOT the STI denominators.
    br_org_path = BR / "active_professors_by_institution_type_and_sex.csv"
    br_org = read(br_org_path)
    br_female = get_count(select(br_org, year=YEAR, institution_type_code="1",
                                sex="Female"), "professor_count")
    br_male = get_count(select(br_org, year=YEAR, institution_type_code="1",
                              sex="Male"), "professor_count")
    check(br_female + br_male, br_uni_staff, "BR university professor counts")
    rows.append(context_row("Brazil", "2023", "female_share_of_university_professors",
                br_female, br_uni_staff, "Female active university professors",
                "All active university professors", "Distinct masked person identifiers",
                "BR_CENSUS_2023", br_org_path.relative_to(ROOT).as_posix(),
                "All fields, universities only; not restricted to course-linked professors."))
    de_group_path = DE / "principal_academic_personnel_by_group_and_institution_type_and_sex.csv"
    de_prof = select(read(de_group_path), year=YEAR, institution_type="Universities",
                     personnel_group_de="Professoren")
    rows.append(context_row("Germany", "2023", "female_share_of_university_professors",
                get_count(de_prof, "female_count"), get_count(de_prof, "total_count"),
                "Female Professoren at universities", "All Professoren at universities",
                "Employment cases", "DE_PERSONNEL_2023_05", de_group_path.relative_to(ROOT).as_posix(),
                "Specific professorial rank; universities only, not the combined STI universe."))

    return rows


def sti_row(country, general_f, general_m, sti_f, sti_m, population, unit, sources):
    general_total = general_f + general_m
    sti_total = sti_f + sti_m
    general_share = pct(general_f, general_total)
    sti_share = pct(sti_f, sti_total)
    return {
        "year": YEAR, "country": country, "reference_population": population,
        "count_unit": unit, "overall_total": general_total,
        "overall_female_count": general_f, "overall_male_count": general_m,
        "sti_total": sti_total, "sti_female_count": sti_f, "sti_male_count": sti_m,
        "sti_share_of_overall_percent": f"{pct(sti_total, general_total):.6f}",
        "overall_female_share_percent": f"{general_share:.6f}",
        "sti_female_share_percent": f"{sti_share:.6f}",
        "female_share_change_percentage_points": f"{sti_share - general_share:.6f}",
        "source_dataset": sources,
    }


def prepare_sti_comparison():
    br_path = BR / "course_linked_university_professors_by_sex.csv"
    br = read(br_path)
    br_f = get_count(select(br, year=YEAR, sex="Female"), "professor_count")
    br_m = get_count(select(br, year=YEAR, sex="Male"), "professor_count")
    br_sti_path = BR / "g01_sti_professors_by_sector.csv"
    br_sti = select(read(br_sti_path), year=YEAR, is_total=1)
    br_row = sti_row("Brazil", br_f, br_m, get_count(br_sti, "female_count"),
                     get_count(br_sti, "male_count"),
                     "Active university professors linked to undergraduate/sequential courses; selected CINE STI fields",
                     "Distinct masked person identifiers",
                     f"{br_path.relative_to(ROOT).as_posix()};{br_sti_path.relative_to(ROOT).as_posix()}")
    de_path = DE / "professor_sti_population_totals.csv"
    de = read(de_path)
    de_all = select(de, year=YEAR, scope="all_fields")
    de_sti = select(de, year=YEAR, scope="selected_sti_fields")
    check(de_all["institution_scope"], de_sti["institution_scope"], "DE institutional scope")
    de_row = sti_row("Germany", get_count(de_all, "female_count"), get_count(de_all, "male_count"),
                     get_count(de_sti, "female_count"), get_count(de_sti, "male_count"),
                     "Professoren at universities + pedagogical + theological higher education institutions; selected STI fields",
                     "Employment cases", de_path.relative_to(ROOT).as_posix())
    check(de_row["overall_total"], get_count(de_all, "total_count"), "DE overall total")
    check(de_row["sti_total"], get_count(de_sti, "total_count"), "DE STI total")

    # Validate the reusable dataset independently against the unchanged G08 input.
    g08 = read(COMPARATIVE / "g08_female_representation_in_academia_and_sti.csv")
    for row in (br_row, de_row):
        for scope, prefix in (("all_fields", "overall"), ("selected_sti_fields", "sti")):
            original = select(g08, year=YEAR, country=row["country"], scope=scope)
            check(row[f"{prefix}_total"], get_count(original, "total"), "G08 reference total")
            check(row[f"{prefix}_female_count"], get_count(original, "female_count"), "G08 female count")
    return [br_row, de_row]


def render(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def main():
    datasets = {
        "higher_education_context.csv": prepare_context(),
        "sti_comparison.csv": prepare_sti_comparison(),
    }
    outputs = {OUTPUT / name: render(rows) for name, rows in datasets.items()}
    for path, content in outputs.items():
        if path.exists() and path.read_text(encoding="utf-8-sig") != content:
            raise FileExistsError(f"Existing output differs: {path}. Review before replacing.")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for path, content in outputs.items():
        if not path.exists():
            path.write_text(content, encoding="utf-8", newline="")
        print(f"Prepared {path.relative_to(ROOT)}")
    print(f"Validation complete: {len(outputs)} comparative CSVs (2023).")
    print("G08 and national datasets are unchanged.")


if __name__ == "__main__":
    main()
