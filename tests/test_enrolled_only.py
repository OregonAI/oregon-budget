"""Joins exist only for bills that have an Enrolled version (oregon-budget#84).

Owner decision, 2026-12-03: a bill whose mirrored text never got past Introduced gets no
join, because "HB 2408 appropriates to X" beside the agency's real spending states a law that
the mirror gives no sign was ever passed. The bill's appropriation document stays and says so.

What the mirror knows is which TEXT VERSIONS exist (`bill_text_versions_available` on the
sibling's measure document). "Enrolled" means the bill passed both chambers; it is not a
record of the Governor's action, so nothing here says "enacted", "signed" or "law".

Three states, never two: True (an Enrolled version exists), False (versions are listed and
none is Enrolled), None (the sibling gave no version list -- we do not know). Unknown is not
"dead": it gets no join either (an honest none beats a wrong one) but is reported apart.

Offline, synthetic documents; the real corpus is covered by the generators' --check modes.
"""
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build_joins                                              # noqa: E402
import extract_appropriations as ex                             # noqa: E402


# ---- the sibling's version list becomes one of three states -----------------------------

@pytest.mark.parametrize("versions, expected", [
    (["Enrolled", "Introduced"], True),
    (["Introduced"], False),
    (["Introduced", "A-Engrossed"], False),
    (None, None),
    ([], None),
])
def test_enrollment_is_true_false_or_unknown(versions, expected):
    assert ex.enrollment(versions) is expected


# ---- the appropriation document says which state its bill is in -------------------------

BILL = (
    "there is appropriated to the Higher Education Coordinating Commission, for the "
    "biennium beginning July 1, 2025, out of the General Fund, the amount of $22,500,000, "
    "which shall be allocated to Oregon State University."
)
TITLE = "HB 9999 (2025R1): Appropriates moneys from the General Fund to a test body."


def make_doc(versions):
    measure = {"id": "measure-2025r1-hb9999", "citation": "2025 Regular Session House Bill 9999",
               "title": TITLE, "source_url": "https://example.invalid/HB9999/Introduced",
               "snapshot_id": "measure-2025r1-hb9999-introduced", "session": "2025R1",
               "versions": versions}
    parsed = ex.parse_bill(BILL, BILL.splitlines())
    text = ex.build_doc(measure, parsed, ex.reconcile(parsed), "0" * 64, "2026-12-03")
    fm = yaml.safe_load(text.split("---\n", 2)[1])
    body = text.split("---\n", 2)[2]
    return fm, body


def at_a_glance(body):
    """The summary only: the verbatim quoted source lines below it legitimately say
    "appropriated"."""
    return body.split("## At a glance")[1].split("\n## ")[0].split("**Stated")[0]


def prose_without_the_quoted_title(section):
    """The measure's own catch line is quoted verbatim and says 'Appropriates'; that is the
    sibling's wording, attributed to it. Everything else must not assert the appropriation."""
    return "\n".join(l for l in section.splitlines() if TITLE not in l)


def test_a_never_enrolled_bill_carries_the_field_and_the_version_list():
    fm, _ = make_doc(["Introduced"])
    assert fm["enrolled"] is False
    assert fm["bill_text_versions_available"] == ["Introduced"]


def test_a_never_enrolled_bill_says_so_before_anything_else_and_stops_saying_appropriates():
    _, body = make_doc(["Introduced"])
    top = body.split("# Appropriations in")[0]
    assert "NEVER ENROLLED" in top
    assert "No Enrolled version exists" in top
    prose = prose_without_the_quoted_title(at_a_glance(body))
    assert "No Enrolled version exists" in prose
    assert "would have appropriated" in prose
    assert "appropriated to **" not in prose
    assert "appropriates" not in prose.lower()


def test_a_never_enrolled_bill_never_claims_the_governor_acted():
    _, body = make_doc(["Introduced"])
    import re
    for word in ("enacted", "signed", "became law", "chaptered"):
        assert not re.search(rf"\b{word}\b", body.lower()), word


def test_an_enrolled_bill_is_unchanged_in_wording():
    fm, body = make_doc(["Enrolled", "Introduced"])
    assert fm["enrolled"] is True
    assert "NEVER ENROLLED" not in body
    glance = at_a_glance(body)
    assert TITLE in glance
    assert "appropriated to **Higher Education Coordinating Commission**" in glance


def test_a_bill_with_no_version_list_is_unknown_not_dead():
    fm, body = make_doc(None)
    assert fm["enrolled"] is None
    assert "NEVER ENROLLED" not in body
    assert "ENROLLED STATUS UNKNOWN" in body.split("# Appropriations in")[0]


# ---- --check --sibling fails a document whose `enrolled` disagrees with the sibling -----

def sibling_and_bills(tmp_path, monkeypatch, doc_versions, sibling_versions):
    """A one-bill sibling checkout and a bills/ directory holding the document extracted
    from it with `doc_versions`, while the sibling's own measure says `sibling_versions`."""
    import hashlib
    sib = tmp_path / "sibling"
    (sib / "_meta" / "snapshots").mkdir(parents=True)
    (sib / "measures" / "2025R1").mkdir(parents=True)
    snap = sib / "_meta" / "snapshots" / "measure-2025r1-hb9999-introduced.txt"
    snap.write_text(BILL)
    sha = hashlib.sha256(snap.read_bytes()).hexdigest()
    (sib / "measures" / "2025R1" / "measure-2025r1-hb9999.md").write_text(
        "---\n" + yaml.safe_dump({"id": "measure-2025r1-hb9999",
                                  "bill_text_versions_available": sibling_versions})
        + "---\nbody\n")
    measure = {"id": "measure-2025r1-hb9999", "citation": "HB 9999", "title": TITLE,
               "source_url": "https://example.invalid", "session": "2025R1",
               "snapshot_id": "measure-2025r1-hb9999-introduced", "versions": doc_versions}
    parsed = ex.parse_bill(BILL, BILL.splitlines())
    bills = tmp_path / "bills"
    bills.mkdir()
    (bills / "appropriations-2025r1-hb9999.md").write_text(
        ex.build_doc(measure, parsed, ex.reconcile(parsed), sha, "2026-12-03"))
    monkeypatch.setattr(ex, "OUT", bills)
    return sib


def test_check_passes_when_the_document_agrees_with_the_sibling(tmp_path, monkeypatch, capsys):
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Introduced"], ["Introduced"])
    assert ex.check(sib) == 0


def test_check_fails_a_document_that_says_never_enrolled_when_the_sibling_has_enrolled(
        tmp_path, monkeypatch, capsys):
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Introduced"],
                            ["Enrolled", "Introduced"])
    assert ex.check(sib) == 1
    assert "enrolled" in capsys.readouterr().out


def test_check_fails_a_document_that_says_enrolled_when_the_sibling_has_no_such_version(
        tmp_path, monkeypatch, capsys):
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Enrolled", "Introduced"],
                            ["Introduced"])
    assert ex.check(sib) == 1


def test_check_fails_a_document_whose_sibling_measure_is_gone(tmp_path, monkeypatch, capsys):
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Introduced"], ["Introduced"])
    (sib / "measures" / "2025R1" / "measure-2025r1-hb9999.md").unlink()
    assert ex.check(sib) == 1


# ---- build_joins builds a join only for an enrolled bill --------------------------------

MIRROR = frozenset(range(2019, 2027))
BY_NAME = {"test agency": {"das_agency_number": "107", "slug": "test-agency",
                           "name": "Test Agency"}}


def bill(n, enrolled, to="Test Agency", years=(2024, 2025)):
    fm = {"id": f"appropriations-test-hb{n:04d}", "appropriated_to": to,
          "biennium_fiscal_years": list(years)}
    if enrolled != "absent":
        fm["enrolled"] = enrolled
    return fm


def ids(fms):
    return [f["id"] for f in fms]


def test_only_an_enrolled_bill_gets_a_join():
    plan = build_joins.plan_joins([bill(1, True), bill(2, False)], BY_NAME, MIRROR)
    assert ids([fm for fm, _ in plan["joins"]]) == ["appropriations-test-hb0001"]
    assert ids(plan["never_enrolled"]) == ["appropriations-test-hb0002"]


def test_a_never_enrolled_bill_is_reported_even_when_its_agency_would_not_resolve():
    """One reason per bill: no join regardless of agency, so the agency-curation work lists
    stay lists of bills that could actually be joined."""
    plan = build_joins.plan_joins([bill(3, False, to="Nobody At All")], BY_NAME, MIRROR)
    assert ids(plan["never_enrolled"]) == ["appropriations-test-hb0003"]
    assert plan["unresolved"] == [] and plan["joins"] == []


@pytest.mark.parametrize("marker", [None, "absent"])
def test_an_unknown_enrolled_state_is_neither_joined_nor_called_never_enrolled(marker):
    """The rule for 'unknown': an honest none beats a wrong one. A bill with no recorded
    version list is not joined (we cannot say it passed) and not reported as never enrolled
    (we cannot say it did not)."""
    plan = build_joins.plan_joins([bill(4, marker)], BY_NAME, MIRROR)
    assert ids(plan["unknown"]) == ["appropriations-test-hb0004"]
    assert plan["joins"] == [] and plan["never_enrolled"] == []


def test_an_enrolled_bill_that_does_not_resolve_stays_unresolved():
    plan = build_joins.plan_joins([bill(5, True, to="Nobody At All")], BY_NAME, MIRROR)
    assert ids(plan["unresolved"]) == ["appropriations-test-hb0005"]


def test_a_bill_outside_the_mirror_is_outside_whatever_its_enrollment():
    plan = build_joins.plan_joins([bill(6, False, years=(2012, 2013))], BY_NAME, MIRROR)
    assert ids(plan["out_of_range"]) == ["appropriations-test-hb0006"]
    assert plan["never_enrolled"] == []


# ---- the generator deletes the joins it no longer produces ------------------------------

def test_prune_removes_only_the_joins_the_generator_no_longer_produces(tmp_path):
    for name in ("join-a.md", "join-b.md", "join-c.md"):
        (tmp_path / name).write_text("x")
    removed = build_joins.prune_stale(tmp_path, {"join-a", "join-c"})
    assert removed == ["join-b.md"]
    assert sorted(p.name for p in tmp_path.glob("*.md")) == ["join-a.md", "join-c.md"]


# ---- --check fails a join whose bill never got an Enrolled version ----------------------

@pytest.fixture
def bills_dir(tmp_path, monkeypatch):
    d = tmp_path / "bills"
    d.mkdir()
    monkeypatch.setattr(build_joins, "BILLS", d)
    return d


def write_bill(d, fm):
    (d / f"{fm['id']}.md").write_text("---\n" + yaml.safe_dump(fm) + "---\nbody\n")


def join_fm(bill_id="appropriations-test-hb0001"):
    return {"id": "join-test-hb0001-agency-107", "appropriation_document": bill_id}


def test_check_fails_a_join_on_a_never_enrolled_bill(bills_dir, capsys):
    write_bill(bills_dir, bill(1, False))
    assert build_joins.check_enrolled(Path("join.md"), join_fm()) == 1
    assert "never enrolled" in capsys.readouterr().out


def test_check_fails_a_join_on_a_bill_with_unknown_enrollment(bills_dir, capsys):
    write_bill(bills_dir, bill(1, None))
    assert build_joins.check_enrolled(Path("join.md"), join_fm()) == 1


def test_check_passes_a_join_on_an_enrolled_bill(bills_dir):
    write_bill(bills_dir, bill(1, True))
    assert build_joins.check_enrolled(Path("join.md"), join_fm()) == 0


# ---- the drop is visible and countable in _meta/unresolved-agencies.md ------------------

@pytest.fixture
def report(tmp_path, monkeypatch):
    bills = tmp_path / "bills"
    bills.mkdir()
    for fm in (bill(1, True, to="State Forestry Department"),
               bill(2, False), bill(3, False, to="Nobody At All"),
               bill(4, None), bill(5, False, years=(2012, 2013))):
        fm["bill_text_versions_available"] = ["Introduced"]
        write_bill(bills, fm)
    monkeypatch.setattr(build_joins, "BILLS", bills)
    root = tmp_path / "out"
    (root / "_meta").mkdir(parents=True)
    monkeypatch.setattr(build_joins, "ROOT", root)
    reg = tmp_path / "agencies.yml"
    reg.write_text(yaml.safe_dump({"organizations": [
        {"slug": "test-agency", "name": "Test Agency", "oar_name": "Test Agency",
         "das_agency_number": "107"}]}))
    assert build_joins.unresolved_report(reg) == 0
    return (root / "_meta" / "unresolved-agencies.md").read_text()


def never_enrolled_section(text):
    return text.split("## 0. Never enrolled")[1].split("\n## ")[0]


def test_the_report_lists_never_enrolled_bills_by_count_and_id_with_the_reason(report):
    sec = never_enrolled_section(report)
    assert "**2 appropriations.**" in sec
    assert "never enrolled" in sec
    assert "appropriations-test-hb0002" in sec and "appropriations-test-hb0003" in sec
    assert "appropriations-test-hb0005" not in sec          # outside the mirror: not in scope


def test_the_report_keeps_unknown_apart_from_never_enrolled(report):
    sec = report.split("## 0b. Enrolled status unknown")[1].split("\n## ")[0]
    assert "**1 appropriation" in sec and "appropriations-test-hb0004" in sec
    assert "appropriations-test-hb0004" not in never_enrolled_section(report)


def test_the_agency_sections_now_count_only_bills_that_could_be_joined(report):
    """hb0003 names nobody the registry knows, but it was never enrolled, so it is not
    agency-curation work and must not sit in section 4."""
    assert "Nobody At All" not in report.split("## 4. No registry counterpart")[1]
    assert "**1 appropriations** across **1 distinct names**" in report


# ---- downstream: the story exports -------------------------------------------------------

def test_vendor_concentration_slugs_do_not_depend_on_which_bills_have_joins(tmp_path,
                                                                            monkeypatch):
    """The export used to read an agency's registry slug off whichever join document carried
    its code, so retiring never-enrolled joins (#84) silently nulled the slug of any agency
    whose only joins were on such bills (the Legislative Assembly, the Marine Board). An
    agency's identity comes from the crosswalk, the same source the expenditure documents
    use, not from a bill."""
    import build_story_exports as bse
    import link_agency_registry as lar
    monkeypatch.setattr(bse, "JOINS", tmp_path)                 # no join documents at all
    cw = lar.load_crosswalk()
    index, _ = lar.by_das_number(cw["mapping"])
    rows = bse.build_vendor_concentration()["rows"]
    mapped = [r for r in rows if r["agency_code"] in index]
    assert mapped
    assert all(r["agency_registry_slug"] == index[r["agency_code"]]["slug"] for r in mapped)


def test_line_items_say_whether_their_bill_was_enrolled():
    """A story chart can now drop the rows of bills the mirror never shows passing; the
    export carries the field rather than leaving each consumer to re-derive it."""
    import build_story_exports as bse
    items = bse.build_line_items()["items"]
    assert items and all("bill_enrolled" in i for i in items)
    assert any(i["bill_enrolled"] is False for i in items)
    assert any(i["bill_enrolled"] is True for i in items)


# ---- the crosswalk's recorded decisions survive their bills not being joined ------------

import link_agency_registry as lar                              # noqa: E402

REPORT = """# Unresolved agencies

## 0. Never enrolled — no join, by decision

**2 appropriations.**

| appropriation document | recipient the bill names | text versions listed |
|---|---|---|
| `appropriations-2019r1-hb1` | Oregon Climate Authority | Introduced |
| `appropriations-2019r1-hb2` | — | Introduced |

## 0b. Enrolled status unknown — no join

_None._

## 4. No registry counterpart

| bill says | appropriations |
|---|---:|
| Some Board | 1 |
"""


def test_the_report_reader_finds_the_recipients_named_by_unjoined_bills():
    assert lar.unjoined_bodies(REPORT) == ["Oregon Climate Authority"]


def test_a_decision_about_a_body_named_only_by_never_enrolled_bills_is_not_orphaned():
    """Section 4 lists only enrolled bills now, so a reviewed reason for a body that only a
    never-enrolled bill names (the crosswalk's Oregon Climate Authority, HB 5044) would be
    flagged as orphaned. It is still true, and still findable: in section 0."""
    cw = {"mapping": {}, "unmapped": {"Oregon Climate Authority": {
        "basis": "reviewed", "source": "x", "checked": "no registry entry",
        "reason": "A reason that is long enough to count as one."}}}
    bills = {"Oregon Climate Authority": 1}
    named = lar.check(cw, {}, bills, [], ["Some Board"], [],
                      unjoined_bodies=lar.unjoined_bodies(REPORT))
    assert not any("Oregon Climate Authority" in p for p in named), named
    unnamed = lar.check(cw, {}, bills, [], ["Some Board"], [])
    assert any("Oregon Climate Authority" in p for p in unnamed), unnamed
