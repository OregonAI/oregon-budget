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

@pytest.mark.parametrize("versions, closed, expected", [
    (["Enrolled", "Introduced"], True, True),
    (["Introduced"], True, False),
    (["Introduced"], False, None),              # a session not confirmed closed: unknown
    (["Enrolled", "Introduced"], False, True),  # an Enrolled document is positive evidence
    (None, True, None),
    ([], True, None),
])
def test_enrollment_is_true_false_or_unknown(versions, closed, expected):
    """The mirror keeps only Introduced and Enrolled, so "Introduced" alone is the only
    list without Enrolled it can produce. Whether that means "no Enrolled document" or
    "not yet" depends on whether the session's mirror is final."""
    assert ex.enrollment(versions, closed) is expected


# ---- the appropriation document says which state its bill is in -------------------------

BILL = (
    "there is appropriated to the Higher Education Coordinating Commission, for the "
    "biennium beginning July 1, 2025, out of the General Fund, the amount of $22,500,000, "
    "which shall be allocated to Oregon State University."
)
TITLE = "HB 9999 (2025R1): Appropriates moneys from the General Fund to a test body."


MULTI = """SECTION 1.
In addition to and not in lieu of any other appropriation, for the biennium
beginning July 1, 2025, out of the General Fund, there is appropriated:
(1) To the Housing and Community Services Department:
(a) $35,000,000 for deposit in the Manufactured Home Preservation Fund.
(2) To the Department of Land Conservation and Development, the amount of $250,000
to develop model codes.
SECTION 2.
There is appropriated to the Oregon Health Authority, for the biennium beginning
July 1, 2025, out of the General Fund, the amount of $1,000,000, for a study.
"""


def make_doc(versions, text=BILL, closed=frozenset({"2025R1"})):
    measure = {"id": "measure-2025r1-hb9999", "citation": "2025 Regular Session House Bill 9999",
               "title": TITLE, "source_url": "https://example.invalid/HB9999/Introduced",
               "snapshot_id": "measure-2025r1-hb9999-introduced", "session": "2025R1",
               "versions": versions}
    parsed = ex.parse_bill(text, text.splitlines())
    doc = ex.build_doc(measure, parsed, ex.reconcile(parsed), "0" * 64, "2026-12-03",
                       closed_sessions=closed)
    fm = yaml.safe_load(doc.split("---\n", 2)[1])
    body = doc.split("---\n", 2)[2]
    return fm, body


def at_a_glance(body):
    """The summary only: the verbatim quoted source lines below it legitimately say
    "appropriated"."""
    return body.split("## At a glance")[1].split("\n## ")[0].split("**Stated")[0]


def prose_without_the_quoted_title(section):
    """The measure's own catch line is quoted verbatim and says 'Appropriates'; that is the
    sibling's wording, attributed to it. Everything else must not assert the appropriation."""
    return "\n".join(l for l in section.splitlines() if TITLE not in l)


def test_a_bill_with_no_enrolled_document_carries_the_field_and_the_version_list():
    fm, _ = make_doc(["Introduced"])
    assert fm["enrolled"] is False
    assert fm["bill_text_versions_available"] == ["Introduced"]


BANNED_CLAIMS = ("introduced version only", "only version", "lists these text versions", "records which text versions",
                 "never enrolled", "died", "failed", "dead")


def test_a_bill_with_no_enrolled_document_says_exactly_what_the_mirror_knows_before_anything_else():
    """The sibling keeps only an Introduced and an Enrolled document per measure and drops
    every other version, so the page may say "no Enrolled document on file" and what that
    does and does not show -- never "introduced version only", and never that the bill died."""
    _, body = make_doc(["Introduced"])
    top = body.split("# Appropriations in")[0]
    assert "NO ENROLLED DOCUMENT ON FILE" in top
    assert "no Enrolled document on file for this measure" in top
    assert "keeps only Introduced and Enrolled documents" in top
    assert "An Enrolled document means the bill passed both chambers" in top
    assert "no join to agency spending is built" in top
    lowered = top.lower()
    for claim in BANNED_CLAIMS:
        assert claim not in lowered, claim
    prose = prose_without_the_quoted_title(at_a_glance(body))
    assert "no Enrolled document on file" in prose
    assert "would have appropriated" not in prose        # it asserted what the text does
    assert "appropriates" not in prose.lower()
    assert "appropriated to **" not in prose
    for claim in BANNED_CLAIMS:
        assert claim not in prose.lower(), claim


ASSERTIONS = ("appropriates", "appropriated", "appropriation was made", "is appropriated")


def prose_lines(body):
    """Every line that is the corpus's own prose: not a table row, which quotes the bill."""
    return [l.replace("`appropriated_to`", "the recipient field")   # a machine field name
            for l in body.splitlines()
            if not l.lstrip().startswith("|") and TITLE not in l]


def test_the_multi_section_and_multi_recipient_fixture_really_exercises_both_templates():
    """Guard for the two tests below: if the fixture stopped producing a multi-section,
    multi-recipient parse they would pass for the wrong reason."""
    parsed = ex.parse_bill(MULTI, MULTI.splitlines())
    assert len(parsed["sections"]) == 2
    assert len(parsed["recipients_in_itemization"]) == 2


def test_a_no_enrolled_document_multi_section_multi_recipient_bill_asserts_no_appropriation():
    _, body = make_doc(["Introduced"], MULTI)
    for line in prose_lines(body):
        for word in ASSERTIONS:
            assert word not in line.lower(), (word, line)
    assert "2 separate sections" in body                 # the structure is still reported
    assert "MULTIPLE recipients" in body


BLANK = """SECTION 1.
There is appropriated to the Test Board, for the biennium beginning July 1, 2025, out of
the General Fund, the amount of $ , which may be expended for compensation.
"""

MODIFIES = """SECTION 1.
The amount appropriated to the Test Board by section 1, chapter 5, Oregon Laws 2023, for the
biennium beginning July 1, 2023, is increased by $5,000.
"""


@pytest.mark.parametrize("text, claim", [
    (BLANK, "This bill contains"),
    (MODIFIES, "This bill MODIFIES"),
])
def test_the_other_curator_sentences_do_not_speak_for_a_bill_with_no_enrolled_document(
        text, claim):
    """Blank-amount and modifies-prior-laws notes were written as facts about the bill."""
    _, enrolled_body = make_doc(["Enrolled", "Introduced"], text)
    assert claim in enrolled_body, "fixture no longer reaches the template"
    for versions in (["Introduced"], None):
        _, body = make_doc(versions, text)
        assert claim not in body
        for line in prose_lines(body):
            assert "appropriations whose sum" not in line


def test_an_enrolled_multi_section_multi_recipient_bill_keeps_its_wording():
    _, body = make_doc(["Enrolled", "Introduced"], MULTI)
    assert "This bill appropriates in **2 separate sections**" in body
    assert "This bill appropriates to MULTIPLE recipients" in body


def test_a_bill_of_unknown_enrollment_asserts_no_appropriation_either():
    _, body = make_doc(None, MULTI)
    for line in prose_lines(body):
        for word in ASSERTIONS:
            assert word not in line.lower(), (word, line)


def test_a_bill_with_no_enrolled_document_never_claims_the_governor_acted():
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


def test_a_bill_in_a_session_not_confirmed_closed_is_unknown_not_without_an_enrolled_document():
    """The owner: a session still in progress must not be treated as having no enrolled
    bills. With only an Introduced document on file and the session unlisted, the page says
    the state is unknown and why; listing the session makes the same bill 'no Enrolled
    document on file'."""
    fm, body = make_doc(["Introduced"], closed=frozenset())
    assert fm["enrolled"] is None
    assert fm["enrollment_unknown_reason"] == "session not confirmed closed"
    top = body.split("# Appropriations in")[0]
    assert "ENROLLMENT NOT KNOWN" in top and "session not confirmed closed" in top
    assert "NO ENROLLED DOCUMENT ON FILE" not in body
    fm, body = make_doc(["Introduced"], closed=frozenset({"2025R1"}))
    assert fm["enrolled"] is False
    assert "enrollment_unknown_reason" not in fm
    assert "NO ENROLLED DOCUMENT ON FILE" in body


def test_a_bill_with_no_version_list_is_unknown_not_dead():
    fm, body = make_doc(None)
    assert fm["enrolled"] is None
    assert "NEVER ENROLLED" not in body
    assert "ENROLLMENT NOT KNOWN" in body.split("# Appropriations in")[0]
    assert fm["enrollment_unknown_reason"] == "no version list"


# ---- --check --sibling fails a document whose `enrolled` disagrees with the sibling -----

CLOSED_BASIS = {"retrieved": "2026-07-27", "latest_measure_modified_date": "2025-06-23"}


def sibling_and_bills(tmp_path, monkeypatch, doc_versions, sibling_versions,
                      closed=({"2025R1": CLOSED_BASIS})):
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
                                  "retrieved": "2026-07-27",
                                  "measure_modified_date": "2025-06-23T15:57:38",
                                  "bill_text_versions_available": sibling_versions})
        + "---\nbody\n")
    measure = {"id": "measure-2025r1-hb9999", "citation": "HB 9999", "title": TITLE,
               "source_url": "https://example.invalid", "session": "2025R1",
               "snapshot_id": "measure-2025r1-hb9999-introduced", "versions": doc_versions}
    parsed = ex.parse_bill(BILL, BILL.splitlines())
    bills = tmp_path / "bills"
    bills.mkdir()
    (bills / "appropriations-2025r1-hb9999.md").write_text(
        ex.build_doc(measure, parsed, ex.reconcile(parsed), sha, "2026-12-03",
                     closed_sessions=frozenset(closed)))
    monkeypatch.setattr(ex, "OUT", bills)
    closed_file = tmp_path / "closed-sessions.yml"
    closed_file.write_text(yaml.safe_dump({"sessions": closed}))
    monkeypatch.setattr(ex, "CLOSED_SESSIONS", closed_file)
    return sib


def test_check_passes_when_the_document_agrees_with_the_sibling(tmp_path, monkeypatch, capsys):
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Introduced"], ["Introduced"])
    assert ex.check(sib) == 0


def test_check_fails_a_document_that_says_no_enrolled_document_when_the_sibling_has_enrolled(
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


def test_check_fails_when_a_listed_session_no_longer_matches_its_recorded_basis(
        tmp_path, monkeypatch, capsys):
    """A session is listed as closed on evidence taken from the sibling (when it was last
    retrieved, when its latest measure last changed). If the sibling has since moved on, the
    listing is stale and the check says so, instead of vouching for a mirror it has not seen."""
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Introduced"], ["Introduced"],
                            closed={"2025R1": {**CLOSED_BASIS,
                                               "latest_measure_modified_date": "2025-01-01"}})
    assert ex.check(sib) == 1
    out = capsys.readouterr().out
    assert "closed-sessions.yml" in out and "2025R1" in out


def test_check_fails_a_document_that_decided_for_a_session_the_file_does_not_list(
        tmp_path, monkeypatch, capsys):
    """Extracted while 2025R1 was listed (-> enrolled: false); the listing is later removed.
    The document's `false` is no longer justified: the check forces a re-extract."""
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Introduced"], ["Introduced"])
    (tmp_path / "closed-sessions.yml").write_text(yaml.safe_dump({"sessions": {}}))
    assert ex.check(sib) == 1


def test_the_basis_is_computed_from_the_sibling_not_typed(tmp_path, monkeypatch):
    sib = sibling_and_bills(tmp_path, monkeypatch, ["Introduced"], ["Introduced"])
    assert ex.session_basis(sib, "2025R1") == CLOSED_BASIS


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
    assert ids(plan["no_enrolled"]) == ["appropriations-test-hb0002"]


def test_a_bill_with_no_enrolled_document_is_reported_even_when_its_agency_would_not_resolve():
    """One reason per bill: no join regardless of agency, so the agency-curation work lists
    stay lists of bills that could actually be joined."""
    plan = build_joins.plan_joins([bill(3, False, to="Nobody At All")], BY_NAME, MIRROR)
    assert ids(plan["no_enrolled"]) == ["appropriations-test-hb0003"]
    assert plan["unresolved"] == [] and plan["joins"] == []


@pytest.mark.parametrize("marker", [None, "absent"])
def test_an_unknown_enrolled_state_is_neither_joined_nor_called_no_enrolled_document(marker):
    """The rule for 'unknown': an honest none beats a wrong one. A bill with no recorded
    version list is not joined (we cannot say it passed) and not reported as never enrolled
    (we cannot say it did not)."""
    plan = build_joins.plan_joins([bill(4, marker)], BY_NAME, MIRROR)
    assert ids(plan["unknown"]) == ["appropriations-test-hb0004"]
    assert plan["joins"] == [] and plan["no_enrolled"] == []


def test_an_enrolled_bill_that_does_not_resolve_stays_unresolved():
    plan = build_joins.plan_joins([bill(5, True, to="Nobody At All")], BY_NAME, MIRROR)
    assert ids(plan["unresolved"]) == ["appropriations-test-hb0005"]


def test_a_bill_outside_the_mirror_is_outside_whatever_its_enrollment():
    plan = build_joins.plan_joins([bill(6, False, years=(2012, 2013))], BY_NAME, MIRROR)
    assert ids(plan["out_of_range"]) == ["appropriations-test-hb0006"]
    assert plan["no_enrolled"] == []


# ---- the generator deletes the joins it no longer produces ------------------------------

def write_join(d, n):
    """A file shaped like the generator's output: id == stem, the join id pattern, and the
    frontmatter keys only build() writes."""
    name = f"join-2025r1-hb{n:04d}-agency-107"
    (d / f"{name}.md").write_text("---\n" + yaml.safe_dump({
        "id": name, "doc_type": "dataset_doc", "appropriation_document":
        f"appropriations-2025r1-hb{n:04d}", "joins": []}) + "---\nbody\n")
    return name


def test_prune_removes_only_the_joins_the_generator_no_longer_produces(tmp_path):
    names = [write_join(tmp_path, n) for n in range(1, 4)]
    removed = build_joins.prune_stale(tmp_path, {names[0], names[2]})
    assert removed == [f"{names[1]}.md"]
    assert sorted(p.stem for p in tmp_path.glob("*.md")) == [names[0], names[2]]


def test_prune_never_touches_a_markdown_file_that_is_not_a_generated_join(tmp_path):
    """Review A7: it used to unlink every joins/*.md it had not just produced, so a hand-
    written README.md or notes file in joins/ went with the stale joins."""
    stale = write_join(tmp_path, 1)
    (tmp_path / "README.md").write_text("# how joins are read\n")
    (tmp_path / "join-notes.md").write_text("---\nid: join-notes\n---\nhand written\n")
    # right name and id, but none of the keys the generator writes
    (tmp_path / "join-2025r1-hb0099-agency-107.md").write_text(
        "---\nid: join-2025r1-hb0099-agency-107\n---\nnot generated\n")
    # right name, wrong id inside
    (tmp_path / "join-2025r1-hb0098-agency-107.md").write_text(
        "---\nid: something-else\nappropriation_document: x\njoins: []\n---\n")
    (tmp_path / "join-nofrontmatter.md").write_text("no frontmatter at all")
    assert build_joins.prune_stale(tmp_path, set()) == [f"{stale}.md"]
    assert sorted(p.name for p in tmp_path.glob("*.md")) == [
        "README.md", "join-2025r1-hb0098-agency-107.md", "join-2025r1-hb0099-agency-107.md",
        "join-nofrontmatter.md", "join-notes.md"]


def test_prune_refuses_to_delete_an_unusually_large_share_unless_confirmed(tmp_path):
    """A re-run against a regressed sibling (every enrolled list truncated to Introduced)
    would retire every join and look like a clean run. More than max(5, 10%) of the joins on
    disk stops the run, deletes nothing, and says how to confirm."""
    names = [write_join(tmp_path, n) for n in range(1, 41)]            # 40 on disk: limit 5
    keep = set(names[:34])                                              # 6 stale: over it
    with pytest.raises(build_joins.PruneRefused) as e:
        build_joins.prune_stale(tmp_path, keep)
    assert "6 of 40" in str(e.value) and "--allow-prune" in str(e.value)
    assert len(list(tmp_path.glob("*.md"))) == 40                      # nothing deleted
    assert len(build_joins.prune_stale(tmp_path, keep, allow_large=True)) == 6
    assert len(list(tmp_path.glob("*.md"))) == 34


def test_prune_allows_a_small_retirement_without_a_flag(tmp_path):
    names = [write_join(tmp_path, n) for n in range(1, 41)]
    assert len(build_joins.prune_stale(tmp_path, set(names[:35]))) == 5      # at the limit


def test_a_refused_run_writes_nothing_either(tmp_path):
    """Refusal comes before any write: a half-applied run (new joins written, old ones left)
    is a worse state than the one the owner can inspect."""
    old = [write_join(tmp_path, n) for n in range(1, 41)]
    before = {p.name: p.read_text() for p in tmp_path.glob("*.md")}
    docs = {old[0]: "changed text", "join-2025r1-hb9999-agency-107": "new"}
    with pytest.raises(build_joins.PruneRefused):
        build_joins.apply_joins(tmp_path, docs)
    assert {p.name: p.read_text() for p in tmp_path.glob("*.md")} == before
    removed = build_joins.apply_joins(tmp_path, docs, allow_large=True)
    assert len(removed) == 39
    assert (tmp_path / "join-2025r1-hb9999-agency-107.md").read_text() == "new"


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


def test_check_fails_a_join_on_a_no_enrolled_document_bill(bills_dir, capsys):
    write_bill(bills_dir, bill(1, False))
    assert build_joins.check_enrolled(Path("join.md"), join_fm()) == 1
    assert "without an Enrolled document on file" in capsys.readouterr().out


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
               bill(4, None), bill(5, False, years=(2012, 2013)),
               bill(6, None)):
        fm["bill_text_versions_available"] = ["Introduced"]
        if fm["enrolled"] is None:
            fm["enrollment_unknown_reason"] = ("session not confirmed closed"
                                               if fm["id"].endswith("6") else "no version list")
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


def no_enrolled_section(text):
    return text.split("## 0. No Enrolled document on file")[1].split("\n## ")[0]


def test_the_report_lists_bills_with_no_enrolled_document_by_count_and_id_with_the_reason(report):
    sec = no_enrolled_section(report)
    assert "**2 appropriations.**" in sec
    assert "no Enrolled document on file" in sec
    assert "keeps only Introduced and Enrolled documents" in sec
    assert "An Enrolled document means the bill passed both chambers" in sec
    low = sec.lower()
    for claim in ("never enrolled", "lists the bill's text versions", "introduced version only",
                  "never passed", "died"):
        assert claim not in low, claim
    assert "appropriations-test-hb0002" in sec and "appropriations-test-hb0003" in sec
    assert "appropriations-test-hb0005" not in sec          # outside the mirror: not in scope


def test_the_report_keeps_unknown_apart_from_no_enrolled_document(report):
    sec = report.split("## 0b. Enrollment not known")[1].split("\n## ")[0]
    assert "appropriations-test-hb0004" in sec and "no version list" in sec
    assert "appropriations-test-hb0004" not in no_enrolled_section(report)


def test_the_unknown_section_gives_each_bills_reason(report):
    sec = report.split("## 0b. Enrollment not known")[1].split("\n## ")[0]
    assert "**2 appropriations.**" in sec
    row4 = next(l for l in sec.splitlines() if "appropriations-test-hb0004" in l)
    row6 = next(l for l in sec.splitlines() if "appropriations-test-hb0006" in l)
    assert "no version list" in row4 and "session not confirmed closed" not in row4
    assert "session not confirmed closed" in row6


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

## 0. No Enrolled document on file — no join, by decision

**3 appropriations.**

| appropriation document | recipient the bill names | documents on file | resolves in registry |
|---|---|---|---|
| `appropriations-2019r1-hb1` | Oregon Climate Authority | Introduced | no |
| `appropriations-2019r1-hb2` | — | Introduced | — |
| `appropriations-2019r1-hb3` | Resolving Agency | Introduced | yes |

## 0b. Enrollment not known — no join

| appropriation document | recipient the bill names | documents on file | resolves in registry | reason |
|---|---|---|---|---|
| `appropriations-2027r1-hb9` | Future Board | Introduced | no | session not confirmed closed |

## 4. No registry counterpart

| bill says | appropriations |
|---|---:|
| Some Board | 1 |
"""


def test_the_report_reader_finds_the_recipients_named_by_unjoined_bills():
    """Only bodies the registry does NOT resolve count: a body the registry knows is not a
    "no registry counterpart" decision, whatever bill names it."""
    assert lar.unjoined_bodies(REPORT) == ["Oregon Climate Authority", "Future Board"]


def test_a_decision_about_a_body_named_only_by_bills_with_no_enrolled_document_is_not_orphaned():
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


def test_a_decision_about_a_body_the_registry_resolves_is_still_orphaned_when_only_an_unjoined_bill_names_it():
    """The gate must be as strict as before #84. Before, section 4 listed only bodies the
    registry does not resolve, so a "no registry counterpart" reason for a body that DOES
    resolve failed. Section 0 lists every unjoined bill's recipient, so it only counts for
    the rows it marks `resolves in registry: no`; a `yes` row must not launder the entry."""
    cw = {"mapping": {}, "unmapped": {"Resolving Agency": {
        "basis": "reviewed", "source": "x", "checked": "no registry entry",
        "reason": "A reason that is long enough to count as one."}}}
    named = lar.check(cw, {}, {"Resolving Agency": 1}, [], ["Some Board"], [],
                      unjoined_bodies=lar.unjoined_bodies(REPORT))
    assert any("Resolving Agency" in p for p in named), named


def test_a_report_without_the_resolves_column_vouches_for_nothing():
    old = REPORT.replace(" | resolves in registry |", " |").replace("|---|---|---|---|\n", "|---|---|---|\n")
    assert lar.unjoined_bodies(old) == []
