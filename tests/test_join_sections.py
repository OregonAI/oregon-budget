"""A join says what the bill's OWN sections say (oregon-budget#85 review, 2026-12-03).

The recipient, the biennium and the amount of a join come from the sections that name the
recipient: an expenditure limitation is not an appropriation, a section amending an earlier
Act is not a new one, and a section's biennium is its own. Bill documents are produced by the
real extractor from sections copied from the mirror (see test_section_rules.py). Offline;
the spending side is a two-row Parquet written by duckdb, as in test_multi_recipient.py.
"""
import sys
from pathlib import Path

import duckdb
import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_joins                                              # noqa: E402
import extract_appropriations as ex                             # noqa: E402
from test_section_rules import (HB5006_2017_S54, HB5006_2025_S165,  # noqa: E402
                                HB5019_2023, SB5701_S121)

MIRROR = frozenset(range(2019, 2027))


def org(code, slug, name, **kw):
    return {"das_agency_number": code, "slug": slug, "name": name, **kw}


DHS = org("100", "dhs", "Department of Human Services")
HCS = org("914", "hcs", "Housing and Community Services Department")
DEM = org("257", "dem", "Oregon Department of Emergency Management")
JUD = org("198", "jud", "Judicial Department")
BY_NAME = {"department of human services": DHS,
           "housing and community services department": HCS,
           "oregon department of emergency management": DEM,
           "judicial department": JUD}
CW = {"mapping": {c: {"das_agency_number": c, "basis": "das_number", "slug": s}
                  for c, s in (("100", "dhs"), ("914", "hcs"), ("257", "dem"), ("198", "jud"))}}


def bill(text, mid, citation):
    """The bill document's frontmatter, as the extractor writes it, for the section text."""
    session = mid.split("-")[1].upper()
    measure = {"id": mid, "citation": citation, "title": f"{citation}: test",
               "source_url": "https://example.invalid/x", "snapshot_id": f"{mid}-enrolled",
               "session": session, "versions": ["Enrolled", "Introduced"]}
    p = ex.parse_bill(text, text.splitlines())
    doc = ex.build_doc(measure, p, ex.reconcile(p), "0" * 64, "2026-12-03",
                       closed_sessions=frozenset({session}))
    fm = yaml.safe_load(doc.split("---\n", 2)[1])
    fm.setdefault("sibling_corpus", "oregon-legislature")
    return fm


HB5019 = bill(HB5019_2023, "measure-2023r1-hb5019", "2023 Regular Session House Bill 5019")


@pytest.fixture
def mirror_glob(tmp_path, monkeypatch):
    d = tmp_path / "mirror"
    d.mkdir()
    con = duckdb.connect()
    for y in range(2022, 2026):
        for code in ("100", "914", "257", "198"):
            con.execute(f"copy (select {y}::smallint as fiscal_year, '{code}' as agency, "
                        f"'ACME' as vendor, 10.00::decimal(18,2) as expense) "
                        f"to '{d / f'expenditures-{code}-{y}.parquet'}' (format parquet)")
    con.close()
    monkeypatch.setattr(build_joins, "GLOB", str(d / "*.parquet"))


def built(fm, joins=None):
    plan = build_joins.plan_joins([fm], BY_NAME, MIRROR)
    con = duckdb.connect()
    try:
        out = {}
        for view, o in plan["joins"]:
            doc_id, text = build_joins.build(view, o, con, "2026-12-03", CW, mirror=MIRROR,
                                             in_progress=frozenset())
            out[doc_id] = (yaml.safe_load(text.split("---\n", 2)[1]), text)
        return plan, out
    finally:
        con.close()


def test_a_recipient_with_one_biennium_in_the_bill_is_joined_under_that_one(mirror_glob):
    """join-2023r1-hb5019-agency-100 said the bill appropriates to the Department of Human
    Services for the biennium ending 2023 and set FY2022-23 spending beside it. Every one of
    its sections says "beginning July 1, 2023": FY2024-25."""
    _, joins = built(HB5019)
    jfm, text = joins["join-2023r1-hb5019-agency-100"]
    assert jfm["biennium"] == "beginning 2023"
    assert jfm["fiscal_years"] == [2024, 2025]
    assert jfm["bill_recipients"][0]["stated_amounts"] == [12500000]
    assert "FY2022" not in jfm["title"]


def test_a_recipient_in_two_bienniums_gets_a_join_for_each_and_no_combined_total(mirror_glob):
    """Housing and Community Services: $7,386,826 for the biennium ending June 30, 2023
    (section 1) and $26,213,174 for the one beginning July 1, 2023 (section 2). The join of
    the bill's first biennium keeps the plain id; the other carries its first fiscal year."""
    _, joins = built(HB5019)
    first, _ = joins["join-2023r1-hb5019-agency-914"]
    second, _ = joins["join-2023r1-hb5019-agency-914-fy2024"]
    assert (first["biennium"], first["fiscal_years"]) == ("ending 2023", [2022, 2023])
    assert first["bill_recipients"][0]["stated_amounts"] == [7386826]
    assert (second["biennium"], second["fiscal_years"]) == ("beginning 2023", [2024, 2025])
    assert second["bill_recipients"][0]["stated_amounts"] == [26213174]
    assert not any("33,600,000" in t for _, t in joins.values())


def test_a_join_over_one_biennium_does_not_print_the_other_biennium_amounts(mirror_glob):
    _, joins = built(HB5019)
    _, text = joins["join-2023r1-hb5019-agency-914"]
    assert "$7,386,826" in text and "$26,213,174" not in text
    _, text = joins["join-2023r1-hb5019-agency-914-fy2024"]
    assert "$26,213,174" in text and "$7,386,826" not in text


def test_a_join_document_id_still_matches_the_generated_join_pattern():
    for doc_id in ("join-2023r1-hb5019-agency-914", "join-2023r1-hb5019-agency-914-fy2024"):
        assert build_joins.JOIN_ID.match(doc_id)


def test_a_limitation_is_in_no_join(mirror_glob):
    """HB 5006 (2017) section 54: the Judicial Department's join states $1,200,000, the one
    appropriation, and none of the $213 million set as maximum limits for payment of
    expenses."""
    fm = bill(HB5006_2017_S54, "measure-2017r1-hb5006", "2017 Regular Session House Bill 5006")
    _, joins = built(fm)
    jfm, text = joins["join-2017r1-hb5006-agency-198"]
    assert jfm["bill_recipients"][0]["stated_amounts"] == [1200000]
    assert "$1,200,000" in text
    for amount in ("17,942,354", "195,200,000"):
        assert amount not in text


def test_a_body_named_only_by_an_amending_section_gets_no_join(mirror_glob):
    """HB 5006 (2025) section 165 restates a 2021 grant; the join said the 2025 bill
    appropriates $3,000,000 to Housing and Community Services for 2025-27."""
    fm = bill(HB5006_2025_S165, "measure-2025r1-hb5006", "2025 Regular Session House Bill 5006")
    plan, joins = built(fm)
    assert joins == {} and plan["joins"] == []


def test_an_amended_restatement_of_an_earlier_appropriation_is_not_counted_again(mirror_glob):
    fm = bill(HB5006_2025_S165 + HB5019_2023.replace("SECTION 16.", "SECTION 166."),
              "measure-2025r1-hb5006", "2025 Regular Session House Bill 5006")
    _, joins = built(fm)
    assert not any(j[0]["bill_recipients"][0]["name"] == "Housing and Community Services "
                   "Department" and 3000000 in j[0]["bill_recipients"][0]["stated_amounts"]
                   for j in joins.values())


def test_a_section_with_no_stated_biennium_is_named_but_credited_no_amount(mirror_glob):
    text = HB5019_2023 + (
        "SECTION 17. In addition to and not in lieu of any other appropriation, there is "
        "appropriated to the Department of Human Services, for the period beginning on the "
        "effective date of this 2022 Act and ending January 1, 2023, out of the General "
        "Fund, the amount of $99,714,661 for grants.\n")
    fm = bill(text, "measure-2023r1-hb5019", "2023 Regular Session House Bill 5019")
    _, joins = built(fm)
    jfm, body = joins["join-2023r1-hb5019-agency-100"]
    assert jfm["bill_recipients"][0]["stated_amounts"] == [12500000]
    assert "99,714,661" not in body
    assert "state no biennium" in body


def test_the_join_says_adjustments_to_earlier_appropriations_are_not_read(mirror_glob):
    text = HB5019_2023 + SB5701_S121.split("SECTION 121a.")[0].replace(
        "Oregon Business Development Department", "Department of Human Services")
    fm = bill(text, "measure-2023r1-hb5019", "2023 Regular Session House Bill 5019")
    _, joins = built(fm)
    _, body = joins["join-2023r1-hb5019-agency-100"]
    assert "is increased by" in body and "is decreased by" in body
    assert "not read" in body


# ---- --check re-derives each join's biennium and figures from the BILL ---------------------

def written(tmp_path, monkeypatch, join_fm, bill_fm=HB5019):
    (tmp_path / "bills").mkdir(exist_ok=True)
    (tmp_path / "bills" / f"{bill_fm['id']}.md").write_text(
        "---\n" + yaml.safe_dump(bill_fm) + "---\nx\n")
    p = tmp_path / "join.md"
    p.write_text("---\n" + yaml.safe_dump(join_fm) + "---\nbody\n")
    monkeypatch.setattr(build_joins, "BILLS", tmp_path / "bills")
    return p


def a_join(mirror_glob_unused=None, doc="join-2023r1-hb5019-agency-100"):
    _, joins = built(HB5019)
    return joins[doc][0]


def test_check_accepts_a_join_as_the_builder_writes_it(tmp_path, monkeypatch, mirror_glob):
    fm = a_join()
    p = written(tmp_path, monkeypatch, fm)
    assert build_joins.check_coverage(p, fm, MIRROR) == 0
    assert build_joins.check_recipients(p, fm) == 0


def test_check_fails_a_join_that_carries_the_bills_first_biennium_for_a_recipient_the_bill_names_for_another(
        tmp_path, monkeypatch, mirror_glob, capsys):
    """join-2023r1-hb5019-agency-100 as it was on this branch before: FY2022-23, from the
    bill's first biennium."""
    fm = dict(a_join(), fiscal_years=[2022, 2023], biennium="ending 2023")
    p = written(tmp_path, monkeypatch, fm)
    assert build_joins.check_coverage(p, fm, MIRROR) >= 1


def test_check_fails_a_join_whose_recipient_figures_are_not_the_bills(
        tmp_path, monkeypatch, mirror_glob, capsys):
    fm = a_join()
    fm["bill_recipients"][0] = dict(fm["bill_recipients"][0], stated_amounts=[26213174])
    p = written(tmp_path, monkeypatch, fm)
    assert build_joins.check_recipients(p, fm) == 1
    assert "not in" in capsys.readouterr().out


def test_check_fails_a_join_that_claims_a_recipient_the_bill_does_not_have(
        tmp_path, monkeypatch, mirror_glob, capsys):
    fm = a_join()
    fm["bill_recipients"][0] = dict(fm["bill_recipients"][0], name="Department of Revenue")
    p = written(tmp_path, monkeypatch, fm)
    assert build_joins.check_recipients(p, fm) == 1


def test_an_enrolled_bill_that_only_restates_earlier_acts_is_reported_not_called_out_of_range(
        mirror_glob):
    """2024R1 HB 5203 states no biennium of its own: every section is an amended earlier
    Act's. "Outside the mirror's years" would be a claim about a biennium nobody stated; the
    bill is reported as what it is, an enrolled bill with no recipient this corpus reads."""
    fm = bill(HB5006_2025_S165, "measure-2025r1-hb5006", "2025 Regular Session House Bill 5006")
    plan = build_joins.plan_joins([fm], BY_NAME, MIRROR)
    assert plan["out_of_range"] == [] and plan["joins"] == []
    assert [u["id"] for u in plan["unresolved"]] == [fm["id"]]


# ---- second review, finding 6: rules the first fix pass left untested ---------------------

def test_the_recipient_count_is_of_bodies_not_of_entries(mirror_glob):
    """HB 5019 (2023) names three bodies; Housing and Emergency Management are each named for
    two bienniums, so the bill has five recipient ENTRIES."""
    assert len(HB5019["appropriation_recipients"]) == 5
    _, joins = built(HB5019)
    counts = {fm["bill_recipient_count"] for fm, _ in joins.values()}
    assert counts == {3}


def test_a_biennium_outside_the_mirror_gets_no_join_though_the_body_has_others(mirror_glob):
    """CONSTRUCTED: HB 5019's section 16 plus the same body for "the biennium ending June 30,
    2015" (FY2014-FY2015, before the mirror's FY2019). One join, for the biennium the mirror
    holds; none is built to nothing."""
    text = (
        "SECTION 16. In addition to and not in lieu of any other appropriation, there is "
        "appropriated to the Department of Human Services, for the biennium beginning July 1, "
        "2023, out of the General Fund, the amount of $12,500,000 for grants.\n"
        "SECTION 17. In addition to and not in lieu of any other appropriation, there is "
        "appropriated to the Department of Human Services, for the biennium ending June 30, "
        "2015, out of the General Fund, the amount of $5,000 for grants.\n")
    fm = bill(text, "measure-2023r1-hb9999", "2023 Regular Session House Bill 9999")
    assert len(fm["appropriation_recipients"]) == 2
    plan, joins = built(fm)
    assert [fm_["biennium"] for fm_, _ in joins.values()] == ["beginning 2023"]
    assert list(joins) == ["join-2023r1-hb9999-agency-100"]
