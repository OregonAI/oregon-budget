"""A part-year fiscal year in the mirror must not make a biennium read as whole (#87).

`mirrored_years` counted every year in the manifest, so the first refresh after
data.oregon.gov carried any FY2027 row would have added 2027 to the window and stripped the
PARTIAL BIENNIUM banner from every 2025-27 join while the mirror held part of one year.
A year is COMPLETE only when its file was fetched after the year closed plus a margin (or the
manifest says `complete` itself); an incomplete year is named IN PROGRESS and is not counted.

Parquet is written and read through duckdb only (CI's test job has no pyarrow).
"""
import json
import sys
from pathlib import Path

import duckdb
import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build_joins                                              # noqa: E402


def manifest(tmp_path, entries):
    """entries: {fiscal_year: mirrored_at | dict of extra keys}"""
    files = []
    for y, v in entries.items():
        e = {"fiscal_year": str(y), "file": f"expenditures-{y}.parquet"}
        e.update(v if isinstance(v, dict) else {"mirrored_at": v})
        files.append(e)
    p = tmp_path / "manifest.json"
    p.write_text(json.dumps({"files": files, "mirrored_at": "2027-02-01T00:00:00Z"}))
    return p


LATE = "2030-01-01T00:00:00Z"


# ---- completeness ---------------------------------------------------------------------

def test_a_year_fetched_before_it_closed_is_in_progress_not_mirrored(tmp_path):
    p = manifest(tmp_path, {2026: "2026-12-02T15:51:55Z", 2027: "2027-02-01T00:00:00Z"})
    assert build_joins.mirrored_years(p) == {2026}
    assert build_joins.in_progress_years(p) == {2027}


def test_a_year_fetched_after_it_closed_plus_the_margin_is_complete(tmp_path):
    p = manifest(tmp_path, {2026: "2026-12-02T15:51:55Z", 2027: "2027-12-01T00:00:00Z"})
    assert build_joins.mirrored_years(p) == {2026, 2027}
    assert build_joins.in_progress_years(p) == frozenset()


def test_the_margin_is_a_named_constant_and_the_boundary_is_inclusive(tmp_path):
    from datetime import date, timedelta
    edge = date(2027, 6, 30) + timedelta(days=build_joins.YEAR_CLOSE_MARGIN_DAYS)
    before = (edge - timedelta(days=1)).isoformat() + "T00:00:00Z"
    on = edge.isoformat() + "T00:00:00Z"
    assert build_joins.in_progress_years(manifest(tmp_path, {2027: before})) == {2027}
    assert build_joins.mirrored_years(manifest(tmp_path, {2026: LATE, 2027: on})) == {2026, 2027}


def test_the_90_day_margin_is_pinned_at_89_and_at_a_few_weeks(tmp_path):
    """The relative test above only says the boundary is inclusive WHEREVER the constant
    is. These pin the chosen figure: FY2026 closed 30 June 2026; a file fetched 89 days later
    (27 Sept) is still in progress, one fetched 90 days later (28 Sept) is complete, and one
    fetched three weeks after the close is in progress. 90 is a margin the owner chose, not one
    derived from the data: changing it is a decision, and must fail here."""
    assert build_joins.YEAR_CLOSE_MARGIN_DAYS == 90
    def state(fetched):
        p = manifest(tmp_path, {2025: LATE, 2026: fetched})
        return build_joins.in_progress_years(p)
    assert state("2026-07-21T00:00:00Z") == {2026}          # 21 days after the close
    assert state("2026-09-27T00:00:00Z") == {2026}          # 89 days
    assert state("2026-09-28T00:00:00Z") == frozenset()     # 90 days: complete
    assert state("2026-09-29T00:00:00Z") == frozenset()     # 91 days


def test_a_year_with_no_date_of_its_own_takes_the_manifests_top_level_date(tmp_path):
    """An entry with no `mirrored_at` stands on the manifest's own date: that run reconciled
    the file's count and sum against live data. Without the fallback the year is never
    complete, and the window would be empty."""
    def manifest_with(top):
        p = tmp_path / f"m-{top[:4]}.json"
        p.write_text(json.dumps({"files": [{"fiscal_year": "2026", "file": "x.parquet"}],
                                 "mirrored_at": top}))
        return p
    assert build_joins.mirrored_years(manifest_with("2026-12-02T00:00:00Z")) == {2026}
    assert build_joins.in_progress_years(manifest_with("2026-08-01T00:00:00Z")) == {2026}


def test_an_explicit_complete_flag_beats_the_date_inference(tmp_path):
    p = manifest(tmp_path, {2026: LATE, 2027: {"mirrored_at": LATE, "complete": False},
                            2025: {"mirrored_at": "2025-01-01T00:00:00Z", "complete": True}})
    assert build_joins.mirrored_years(p) == {2025, 2026}
    assert build_joins.in_progress_years(p) == {2027}


def test_a_year_with_no_fetch_date_and_no_flag_is_not_assumed_complete(tmp_path):
    """Unknown is not complete: counting it would reproduce the exact defect."""
    p = tmp_path / "manifest.json"
    p.write_text(json.dumps({"files": [{"fiscal_year": "2026", "file": "x.parquet"}]}))
    assert build_joins.in_progress_years(p) == {2026}
    with pytest.raises(SystemExit):            # and then nothing is mirrored: refuse
        build_joins.mirrored_years(p)


def test_the_committed_manifest_has_every_year_complete():
    """Today FY2019-FY2026 are all complete; FY2027 does not exist yet."""
    assert build_joins.in_progress_years() == frozenset()
    assert build_joins.MIRROR_YEARS == frozenset(range(2019, 2027))


# ---- a missing or malformed manifest exits with a message, not a traceback ---------------

def test_a_missing_manifest_is_a_clear_exit(tmp_path):
    with pytest.raises(SystemExit) as e:
        build_joins.mirrored_years(tmp_path / "nope.json")
    assert "nope.json" in str(e.value) and "ingest_expenditures.py" in str(e.value)


@pytest.mark.parametrize("text", ["not json", "{}", '{"files": [{"file": "x"}]}',
                                  '{"files": [{"fiscal_year": "twenty"}]}'])
def test_a_malformed_manifest_is_a_clear_exit(tmp_path, text):
    p = tmp_path / "manifest.json"
    p.write_text(text)
    with pytest.raises(SystemExit) as e:
        build_joins.mirrored_years(p)
    assert str(p) in str(e.value)


# ---- a gap in the manifest is not a continuous span --------------------------------------

def test_the_span_names_a_gap_instead_of_papering_over_it():
    assert build_joins.fy_span([2019, 2020, 2021, 2022, 2024, 2025, 2026]) == \
        "FY2019–FY2022, FY2024–FY2026"
    assert build_joins.mirror_span(frozenset({2019, 2020, 2022})) == "FY2019–FY2020, FY2022"


def test_continuous_spans_and_single_years_read_as_before():
    assert build_joins.fy_span([2024, 2025]) == "FY2024–FY2025"
    assert build_joins.fy_span([2026]) == "FY2026"


# ---- a join over a biennium whose second year is in progress says so ---------------------

@pytest.fixture
def mirror_glob(tmp_path, monkeypatch):
    d = tmp_path / "mirror"
    d.mkdir()
    con = duckdb.connect()
    for y in (2025, 2026):
        con.execute(f"copy (select {y}::smallint as fiscal_year, '107' as agency, "
                    f"'ACME' as vendor, 10.00::decimal(18,2) as expense) "
                    f"to '{d / f'expenditures-{y}.parquet'}' (format parquet)")
    con.close()
    monkeypatch.setattr(build_joins, "GLOB", str(d / "*.parquet"))


COMPLETE = frozenset(range(2019, 2027))
ORG = {"das_agency_number": "107", "slug": "test-agency", "name": "Test Agency"}
CW = {"mapping": {"TEST, DEPT": {"das_agency_number": "107", "basis": "das_number",
                                 "slug": "test-agency"}}}


def bill(years):
    return {"id": "appropriations-test-hb0000", "citation": "Test HB 0000",
            "source_url": "https://example.invalid/x", "biennium_fiscal_years": years,
            "biennium": "beginning 2025", "sibling_corpus": "oregon-legislature",
            "sibling_document_id": "measure-test-hb0000", "enrolled": True,
            "appropriated_to": "Test Agency"}


def built(years, in_progress):
    con = duckdb.connect()
    try:
        _, text = build_joins.build(bill(years), ORG, con, "2026-12-03", CW,
                                    mirror=COMPLETE, in_progress=in_progress)
    finally:
        con.close()
    return yaml.safe_load(text.split("---\n", 2)[1]), text


def test_an_in_progress_year_keeps_the_join_partial_and_is_named(mirror_glob):
    fm, text = built([2026, 2027], frozenset({2027}))
    assert fm["biennium_coverage"] == "partial"
    assert fm["fiscal_years"] == [2026]
    assert fm["fiscal_years_not_mirrored"] == [2027]
    assert fm["fiscal_years_in_progress"] == [2027]
    assert "PARTIAL BIENNIUM" in text
    assert "IN PROGRESS" in text.split("# Test HB 0000")[0]
    assert [j["key"] for j in fm["joins"]] == ["agency=107;fiscal_year=2026"]


def test_a_year_simply_absent_has_no_in_progress_field(mirror_glob):
    fm, text = built([2026, 2027], frozenset())
    assert "fiscal_years_in_progress" not in fm and "IN PROGRESS" not in text


def test_a_whole_biennium_has_no_in_progress_field(mirror_glob):
    fm, _ = built([2025, 2026], frozenset())
    assert "biennium_coverage" not in fm and "fiscal_years_in_progress" not in fm


def write_join(tmp_path, monkeypatch, fm_extra, body="PARTIAL BIENNIUM"):
    (tmp_path / "bills").mkdir()
    (tmp_path / "bills" / "appropriations-test-hb0000.md").write_text(
        "---\n" + yaml.safe_dump(bill([2026, 2027])) + "---\nx\n")
    fm = {"appropriation_document": "appropriations-test-hb0000", "fiscal_years": [2026],
          "biennium_coverage": "partial", "biennium_fiscal_years": [2026, 2027],
          "fiscal_years_not_mirrored": [2027], **fm_extra}
    p = tmp_path / "join.md"
    p.write_text("---\n" + yaml.safe_dump(fm) + "---\n" + body + "\n")
    monkeypatch.setattr(build_joins, "BILLS", tmp_path / "bills")
    return p, fm


def test_check_fails_a_join_that_hides_that_its_missing_year_is_in_progress(
        tmp_path, monkeypatch, capsys):
    p, fm = write_join(tmp_path, monkeypatch, {})
    assert build_joins.check_coverage(p, fm, COMPLETE, in_progress=frozenset({2027})) == 1
    assert "in progress" in capsys.readouterr().out.lower()


def test_check_accepts_a_join_that_says_it(tmp_path, monkeypatch):
    p, fm = write_join(tmp_path, monkeypatch, {"fiscal_years_in_progress": [2027]},
                       body="PARTIAL BIENNIUM IN PROGRESS")
    assert build_joins.check_coverage(p, fm, COMPLETE, in_progress=frozenset({2027})) == 0


def test_check_fails_an_in_progress_claim_the_manifest_does_not_support(
        tmp_path, monkeypatch, capsys):
    p, fm = write_join(tmp_path, monkeypatch, {"fiscal_years_in_progress": [2027]})
    assert build_joins.check_coverage(p, fm, COMPLETE, in_progress=frozenset()) == 1


# ---- the coverage fields are typed by --check (extra_schema_checks cannot: it parses the
# ---- whole .md, and a frontmatter document is not valid YAML on its own) -----------------

def test_check_fails_a_coverage_field_of_the_wrong_type(tmp_path, monkeypatch, capsys):
    p, fm = write_join(tmp_path, monkeypatch, {"biennium_fiscal_years": ["2026", "2027"]})
    assert build_joins.check_coverage(p, fm, COMPLETE) >= 1
    out = capsys.readouterr().out
    assert "biennium_fiscal_years" in out
    # The TYPE check itself, not the later equality check that also names the field:
    assert "must be a list of integers" in out


def test_check_accepts_a_list_of_integers_and_refuses_booleans_and_strings():
    assert build_joins._is_int_list([2026, 2027]) and build_joins._is_int_list([])
    assert not build_joins._is_int_list(["2026"]) and not build_joins._is_int_list([True])
    assert not build_joins._is_int_list(2026) and not build_joins._is_int_list((2026,))


def test_check_fails_a_biennium_coverage_value_that_is_not_partial(
        tmp_path, monkeypatch, capsys):
    """`biennium_coverage` is "partial" or absent. A join saying "full" is a claim the
    builder never writes, and the check must not let it stand."""
    p, fm = write_join(tmp_path, monkeypatch, {"biennium_coverage": "full"})
    assert build_joins.check_coverage(p, fm, COMPLETE) >= 1
    assert "biennium_coverage must be 'partial' or absent" in capsys.readouterr().out
