"""The join window is what the mirror holds, and a half-mirrored biennium says so.

oregon-budget#82. `MIRROR_YEARS` was the literal `set(range(2019, 2026))`, so FY2026 sat in
data/expenditures/ for a day with every 2025-27 appropriation still "outside the mirror".
It is now read from the manifest, and a biennium the mirror holds only one year of is
joined to that one year AND says so, in prose and in a field.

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


def write_manifest(tmp_path, years):
    m = tmp_path / "manifest.json"
    # `mirrored_at` far after every year closed: a year counts only when it is complete
    # (#87; tests/test_part_year_mirror.py is about the part-year case).
    m.write_text(json.dumps({"files": [{"fiscal_year": str(y), "file": f"expenditures-{y}.parquet",
                                        "mirrored_at": "2030-01-01T00:00:00Z"}
                                       for y in years]}))
    return m


# ---- the window comes from the manifest -------------------------------------------------

def test_window_is_the_manifest_not_a_literal(tmp_path):
    assert build_joins.mirrored_years(write_manifest(tmp_path, [2019, 2020, 2026])) == {
        2019, 2020, 2026}


def test_the_committed_manifest_reaches_fy2026():
    """Fails if the literal ever comes back: the committed mirror holds FY2026."""
    assert 2026 in build_joins.MIRROR_YEARS
    assert build_joins.MIRROR_YEARS == build_joins.mirrored_years(
        ROOT / "data" / "expenditures" / "manifest.json")


def test_an_empty_manifest_is_refused_not_an_empty_window(tmp_path):
    with pytest.raises(SystemExit):
        build_joins.mirrored_years(write_manifest(tmp_path, []))


# ---- the three coverage cases -----------------------------------------------------------

MIRROR = frozenset(range(2019, 2027))                  # FY2019-FY2026, as today


def test_a_fully_mirrored_biennium():
    assert build_joins.biennium_coverage([2024, 2025], MIRROR) == ([2024, 2025], [], "full")


def test_a_half_mirrored_biennium_2025_27_today():
    assert build_joins.biennium_coverage([2026, 2027], MIRROR) == ([2026], [2027], "partial")


def test_a_biennium_not_mirrored_at_all():
    assert build_joins.biennium_coverage([2027, 2028], MIRROR) == ([], [2027, 2028], "none")


def test_the_same_biennium_moves_with_the_mirror():
    old = frozenset(range(2019, 2026))                 # before the FY2026 refresh
    assert build_joins.biennium_coverage([2026, 2027], old)[2] == "none"
    assert build_joins.biennium_coverage([2026, 2027], MIRROR)[2] == "partial"
    full = MIRROR | {2027}                             # once FY2027 is mirrored
    assert build_joins.biennium_coverage([2026, 2027], full)[2] == "full"


def test_the_earlier_half_is_partial_too():
    """2017-19 has FY2018 outside the mirror: same defect, same treatment."""
    assert build_joins.biennium_coverage([2018, 2019], MIRROR) == ([2019], [2018], "partial")


def test_no_biennium_recorded_is_none():
    assert build_joins.biennium_coverage([], MIRROR)[2] == "none"


# ---- build(): the document says it ------------------------------------------------------

@pytest.fixture
def mirror_glob(tmp_path, monkeypatch):
    """A one-agency Parquet mirror for FY2024-FY2026, written through duckdb."""
    d = tmp_path / "mirror"
    d.mkdir()
    con = duckdb.connect()
    for y, amt in ((2024, "10.00"), (2025, "20.00"), (2026, "30.00")):
        con.execute(f"copy (select {y}::smallint as fiscal_year, '107' as agency, "
                    f"'ACME' as vendor, {amt}::decimal(18,2) as expense) "
                    f"to '{d / f'expenditures-{y}.parquet'}' (format parquet)")
    con.close()
    monkeypatch.setattr(build_joins, "GLOB", str(d / "*.parquet"))


def bill(years):
    return {"id": "appropriations-test-hb0000", "citation": "Test HB 0000",
            "source_url": "https://example.invalid/x", "biennium_fiscal_years": years,
            "biennium": "beginning 2025", "sibling_corpus": "oregon-legislature",
            "sibling_document_id": "measure-test-hb0000",
            # #84: a join rests only on a bill with an Enrolled version; these tests are
            # about coverage, so the fixture bill is an enrolled one.
            "enrolled": True}


ORG = {"das_agency_number": "107", "slug": "test-agency", "name": "Test Agency"}
CW = {"mapping": {"TEST, DEPT": {"das_agency_number": "107", "basis": "das_number",
                                 "slug": "test-agency"}}}


def built(years):
    con = duckdb.connect()
    try:
        doc_id, text = build_joins.build(bill(years), ORG, con, "2026-12-03", CW,
                                         mirror=MIRROR)
    finally:
        con.close()
    fm = yaml.safe_load(text.split("---\n", 2)[1])
    return doc_id, fm, text


def test_partial_document_carries_the_machine_readable_fields(mirror_glob):
    _, fm, _ = built([2026, 2027])
    assert fm["biennium_coverage"] == "partial"
    assert fm["biennium_fiscal_years"] == [2026, 2027]
    assert fm["fiscal_years"] == [2026]
    assert fm["fiscal_years_not_mirrored"] == [2027]
    assert [j["key"] for j in fm["joins"]] == ["agency=107;fiscal_year=2026"]


def test_partial_document_says_so_plainly_and_gives_no_ratio(mirror_glob):
    _, fm, text = built([2026, 2027])
    body = text.split("---\n", 2)[2]
    assert "PARTIAL BIENNIUM" in body.split("\n\n")[0] + body.split("\n\n")[1]   # up top
    assert "FY2026 only" in fm["title"] or "FY2026 only" in body
    assert "FY2026–FY2027" in body                    # the whole biennium is named
    assert "holds nothing for FY2027" in body
    assert "FY2026–FY2026" not in text and "FY2026–FY2026" not in fm["title"]
    for banned in ("percent spent", "% spent", "% of the appropriation"):
        assert banned not in text


def test_full_document_has_no_partial_marker(mirror_glob):
    _, fm, text = built([2024, 2025])
    assert "biennium_coverage" not in fm and "fiscal_years_not_mirrored" not in fm
    assert "PARTIAL" not in text and fm["fiscal_years"] == [2024, 2025]
    assert "FY2024–FY2025" in fm["title"]


def test_an_unmirrored_biennium_is_refused_by_build(mirror_glob):
    con = duckdb.connect()
    with pytest.raises(ValueError):
        build_joins.build(bill([2027, 2028]), ORG, con, "2026-12-03", CW, mirror=MIRROR)
    con.close()


# ---- --check refuses a partial join that does not say so --------------------------------

@pytest.fixture
def tree(tmp_path, monkeypatch, mirror_glob):
    """A scratch repo root: one bill, one join, the expenditure docs the join points at."""
    for d in ("bills", "joins", "expenditures", "datasets"):
        (tmp_path / d).mkdir()
    monkeypatch.setattr(build_joins, "ROOT", tmp_path)
    monkeypatch.setattr(build_joins, "OUT", tmp_path / "joins")
    monkeypatch.setattr(build_joins, "BILLS", tmp_path / "bills")
    monkeypatch.setattr(build_joins, "MANIFEST", write_manifest(tmp_path, range(2019, 2027)))
    monkeypatch.setattr(build_joins, "MIRROR_YEARS", MIRROR)
    for y in (2024, 2025, 2026):
        (tmp_path / "expenditures" / f"expenditures-107-fy{y}.md").write_text("x")

    def put(bill_years, mutate=None):
        b = bill(bill_years)
        (tmp_path / "bills" / "appropriations-test-hb0000.md").write_text(
            "---\n" + yaml.safe_dump(b) + "---\n")
        (tmp_path / "bills" / "appropriations-test-hb0000.md").touch()
        con = duckdb.connect()
        doc_id, text = build_joins.build(b, ORG, con, "2026-12-03", CW, mirror=MIRROR)
        con.close()
        head, fm_text, body = text.split("---\n", 2)
        fm = yaml.safe_load(fm_text)
        if mutate:
            mutate(fm)
        (tmp_path / "joins" / f"{doc_id}.md").write_text(
            "---\n" + yaml.safe_dump(fm, sort_keys=False) + "---\n" + body)
    return put


def run_check():
    con = duckdb.connect()
    try:
        return build_joins.check(con)
    finally:
        con.close()


def test_check_accepts_an_honest_partial_join(tree):
    tree([2026, 2027])
    assert run_check() == 0


def test_check_accepts_a_full_join(tree):
    tree([2024, 2025])
    assert run_check() == 0


def test_check_fails_a_partial_join_that_dropped_its_marker(tree, capsys):
    def strip(fm):
        for k in ("biennium_coverage", "fiscal_years_not_mirrored", "biennium_fiscal_years"):
            fm.pop(k, None)
    tree([2026, 2027], strip)
    assert run_check() == 1
    assert "partial" in capsys.readouterr().out.lower()


def test_check_fails_a_partial_join_that_dropped_only_its_banner(tree, capsys):
    """The three fields are all present; only the banner paragraph is gone."""
    tree([2026, 2027])
    p = next((build_joins.OUT).glob("*.md"))
    text = p.read_text()
    assert "PARTIAL BIENNIUM" in text and run_check() == 0
    kept = "\n".join(ln for ln in text.splitlines() if not ln.startswith("> **PARTIAL BIENNIUM"))
    assert "PARTIAL BIENNIUM" not in kept
    p.write_text(kept + "\n")
    assert run_check() == 1
    assert "PARTIAL BIENNIUM banner" in capsys.readouterr().out


def test_check_fails_a_full_join_wrongly_marked_partial(tree):
    tree([2024, 2025], lambda fm: fm.update(biennium_coverage="partial"))
    assert run_check() == 1


@pytest.mark.parametrize("field, wrong, message", [
    ("fiscal_years", [2026, 2027], "fiscal_years"),                 # claims a year not held
    ("fiscal_years_not_mirrored", [2026], "does not say so"),       # names the wrong gap
    ("biennium_fiscal_years", [2024, 2025], "does not say so"),     # carries the wrong biennium
])
def test_check_fails_a_partial_join_with_one_wrong_coverage_field(tree, capsys, field, wrong,
                                                                  message):
    """Each field `check_coverage` re-derives from the bill and the manifest, corrupted on its
    own while everything else stays honest (the PARTIAL BIENNIUM banner included). Without
    one case per field, a mutation that dropped any single comparison left every test green
    (re-review of #83, finding B83-1)."""
    tree([2026, 2027], lambda fm: fm.update({field: wrong}))
    assert run_check() == 1
    assert message in capsys.readouterr().out


# ---- the committed corpus obeys the same rule -------------------------------------------

def test_every_committed_join_over_part_of_a_biennium_says_so():
    mirror = build_joins.MIRROR_YEARS
    n_partial = 0
    for p in sorted((ROOT / "joins").glob("*.md")):
        fm = yaml.safe_load(p.read_text().split("---\n", 2)[1])
        b = yaml.safe_load((ROOT / "bills" / f"{fm['appropriation_document']}.md")
                           .read_text().split("---\n", 2)[1])
        # The biennium of the join is the one its recipient's own sections state, not the
        # bill's first (oregon-budget#85 review, finding 2).
        _, missing, kind = build_joins.biennium_coverage(
            build_joins.join_bill_years(b, fm), mirror)
        assert kind in ("full", "partial"), p.name
        if kind == "partial":
            n_partial += 1
            assert fm["biennium_coverage"] == "partial", p.name
            assert fm["fiscal_years_not_mirrored"] == missing, p.name
            assert "PARTIAL BIENNIUM" in p.read_text(), p.name
        else:
            assert "biennium_coverage" not in fm, p.name
    assert n_partial > 0


# ---- the unresolved report names the window it was measured against ---------------------

def test_unresolved_report_derives_its_window_from_the_mirror(tmp_path, monkeypatch):
    bills = tmp_path / "bills"
    bills.mkdir()
    (tmp_path / "_meta").mkdir()
    fm = {"id": "appropriations-test-hb0001", "appropriated_to": "Nowhere Board",
          "biennium_fiscal_years": [2026, 2027],          # half mirrored -> must be listed
          "enrolled": True}                               # #84: only enrolled bills are listed here
    (bills / "appropriations-test-hb0001.md").write_text("---\n" + yaml.safe_dump(fm) + "---\n")
    reg = tmp_path / "agencies.yml"
    reg.write_text(yaml.safe_dump({"organizations": [
        {"slug": "x", "name": "X", "oar_name": "Xylophone Department", "das_agency_number": "1"}]}))
    monkeypatch.setattr(build_joins, "BILLS", bills)
    monkeypatch.setattr(build_joins, "ROOT", tmp_path)
    monkeypatch.setattr(build_joins, "MIRROR_YEARS", MIRROR)
    assert build_joins.unresolved_report(reg) == 0
    text = (tmp_path / "_meta" / "unresolved-agencies.md").read_text()
    assert "**1 appropriations** across **1 distinct names**" in text
    assert "FY2019–FY2026" in text and "FY2019–FY2025" not in text


def test_check_fails_a_join_whose_recipient_entry_is_not_in_its_bill(tree, capsys):
    """`check()` must run the recipient comparison, not only `check_recipients` alone: the
    join names a recipient entry its bill does not have."""
    def foreign(fm):
        fm["bill_recipients"] = [{"name": "Department of Revenue", "sections": ["9"],
                                  "stated_amounts": [10], "shared_sections": [],
                                  "biennium": "beginning 2025",
                                  "biennium_fiscal_years": [2026, 2027]}]
    tree([2024, 2025], foreign)
    assert run_check() == 1
    assert "is not in appropriations-test-hb0000's appropriation_recipients" \
        in capsys.readouterr().out
