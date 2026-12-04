"""A bill that appropriates to several bodies is joined to ALL of them (oregon-budget#85).

Before, `parse_bill` kept the FIRST "appropriated to the X" in the bill and the join builder
attached the whole bill to X: HB 3992 (2025 special session) gives $300,000 to the Legislative
Policy and Research Committee in one section and $500,000 to the Department of Administrative
Services in the next, and only the first got a join. The bill's document listed both amounts
under the first recipient.

Fixtures are the real sentences of HB 3992 and HB 5047 (2019R1), shortened. Offline.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import extract_appropriations as ex                             # noqa: E402

# 2025S1 HB 3992, sections 9 and 10.
HB3992 = """SECTION 9. In addition to and not in lieu of any other appropriation, there is
appropriated to the Legislative Policy and Research Committee, for the biennium ending
June 30, 2027, out of the General Fund, the amount of $300,000, for implementation.
SECTION 10. In addition to and not in lieu of any other appropriation, there is
appropriated to the Oregon Department of Administrative Services, for the biennium ending
June 30, 2027, out of the General Fund, the amount of $500,000, to undertake a review.
"""

# 2019R1 HB 5047: one recipient (Revenue) named in two sections, another in a third.
HB5047 = """SECTION 2. There is appropriated to the Department of Education, for the
biennium beginning July 1, 2019, out of the General Fund, the amount of $5,504,400.
SECTION 3. There is appropriated to the Department of Revenue, for the biennium beginning
July 1, 2019, out of the General Fund, the amount of $2,789,300.
SECTION 4. There is appropriated to the Department of Revenue, for the biennium beginning
July 1, 2019, out of the General Fund, the amount of $1,165,000.
"""

# One section naming two recipients (2021S2 SB 5561 section 24 does): no per-recipient split.
SHARED = """SECTION 1. There is appropriated to the Housing and Community Services Department,
for the biennium beginning July 1, 2021, out of the General Fund, the amount of $1,000.
SECTION 2. There is appropriated to the Oregon Watershed Enhancement Board, for the
biennium beginning July 1, 2021, out of the General Fund, the amount of $7,000, and there is
appropriated to the Water Resources Department, for the biennium beginning July 1, 2021, out
of the General Fund, the amount of $9,000.
"""


def recipients(text):
    return ex.parse_bill(text, text.splitlines())["recipients"]


def test_each_recipient_the_text_names_is_captured_with_its_section_and_amount():
    assert recipients(HB3992) == [
        {"name": "Legislative Policy and Research Committee", "sections": ["9"],
         "stated_amounts": [300000], "shared_sections": [],
         "biennium": "ending 2027", "biennium_fiscal_years": [2026, 2027]},
        {"name": "Oregon Department of Administrative Services", "sections": ["10"],
         "stated_amounts": [500000], "shared_sections": [],
         "biennium": "ending 2027", "biennium_fiscal_years": [2026, 2027]},
    ]


def test_the_first_recipient_still_fills_appropriated_to():
    """The existing single field is unchanged: the whole pipeline and every reader of
    `appropriated_to` keeps working; `recipients` is additive."""
    assert ex.parse_bill(HB3992, HB3992.splitlines())["appropriated_to"] == \
        "Legislative Policy and Research Committee"


def test_one_recipient_in_two_sections_is_one_entry_with_both_amounts():
    r = recipients(HB5047)
    assert [e["name"] for e in r] == ["Department of Education", "Department of Revenue"]
    assert r[1]["sections"] == ["3", "4"] and r[1]["stated_amounts"] == [2789300, 1165000]


def test_a_section_naming_two_recipients_attributes_no_amount_to_either():
    """The bill states $7,000 and $9,000 in one section and the parsed text does not say
    which belongs to whom. Giving each the first figure, or both, would invent an
    allocation, so the section is recorded as SHARED and carries no amount."""
    r = {e["name"]: e for e in recipients(SHARED)}
    assert r["Housing and Community Services Department"]["stated_amounts"] == [1000]
    for name in ("Oregon Watershed Enhancement Board", "Water Resources Department"):
        assert r[name]["stated_amounts"] == []
        assert r[name]["shared_sections"] == ["2"]


# ---- the bill's own document says who each section is for --------------------------------

def make_doc(text, versions=("Enrolled", "Introduced")):
    import yaml
    measure = {"id": "measure-2025s1-hb3992", "citation": "2025 1st Special Session House Bill 3992",
               "title": "HB 3992 (2025S1): test", "source_url": "https://example.invalid/x",
               "snapshot_id": "measure-2025s1-hb3992-enrolled", "session": "2025S1",
               "versions": list(versions)}
    parsed = ex.parse_bill(text, text.splitlines())
    doc = ex.build_doc(measure, parsed, ex.reconcile(parsed), "0" * 64, "2026-12-03",
                       closed_sessions=frozenset({"2025S1"}))
    return yaml.safe_load(doc.split("---\n", 2)[1]), doc.split("---\n", 2)[2]


def test_the_document_carries_every_recipient_in_its_frontmatter():
    fm, _ = make_doc(HB3992)
    assert [r["name"] for r in fm["appropriation_recipients"]] == [
        "Legislative Policy and Research Committee",
        "Oregon Department of Administrative Services"]
    assert fm["appropriated_to"] == "Legislative Policy and Research Committee"


def test_each_section_names_its_own_recipient_so_amounts_are_not_read_under_the_first():
    _, body = make_doc(HB3992)
    s9 = body.split("## Section 9")[1].split("## Section 10")[0]
    s10 = body.split("## Section 10")[1]
    assert "Legislative Policy and Research Committee" in s9
    assert "Oregon Department of Administrative Services" not in s9
    assert "Oregon Department of Administrative Services" in s10.split("## Curator")[0]


def test_the_section_says_who_it_names_in_a_line_of_its_own():
    """The recipient's name also sits inside the verbatim quotation, so a looser assertion
    cannot tell the per-section line from the quote."""
    _, body = make_doc(HB3992)
    s9 = body.split("## Section 9")[1].split("## Section 10")[0]
    s10 = body.split("## Section 10")[1].split("## Curator")[0]
    assert "Recipient named in this section: **Legislative Policy and Research Committee**." \
        in s9
    assert "Recipient named in this section: **Oregon Department of Administrative " \
        "Services**." in s10


def test_a_section_naming_two_bodies_says_so_and_that_it_does_not_divide_the_amounts():
    _, body = make_doc(SHARED)
    s2 = body.split("## Section 2")[1].split("## Curator")[0]
    assert "Recipients named in this section: **Oregon Watershed Enhancement Board**; " \
        "**Water Resources Department**." in s2
    assert "does not divide the amounts below between them" in s2


def test_the_summary_says_the_bill_names_several_recipients_and_only_what_it_records():
    _, body = make_doc(HB3992)
    glance = body.split("## At a glance")[1].split("## Section")[0]
    assert "2 recipients" in glance
    assert "Oregon Department of Administrative Services" in glance
    for banned in ("enacted", "signed", "became law"):
        assert banned not in body


# ---- plan_joins: one join per recipient that resolves -------------------------------------

import build_joins                                              # noqa: E402

MIRROR = frozenset(range(2019, 2027))


def org(code, slug, name, **kw):
    return {"das_agency_number": code, "slug": slug, "name": name, **kw}


LPRC = org("143", "lprc", "Legislative Policy and Research Committee")
DAS = org("107", "das", "Department of Administrative Services",
          aliases=["Oregon Department of Administrative Services"])
BY_NAME = {"legislative policy and research committee": LPRC,
           "oregon department of administrative services": DAS,
           "department of administrative services": DAS}


def rec(name, sections=("1",), amounts=(), shared=()):
    return {"name": name, "sections": list(sections), "stated_amounts": list(amounts),
            "shared_sections": list(shared)}


def mbill(recipients, to=None, n=1):
    return {"id": f"appropriations-test-hb{n:04d}", "enrolled": True,
            "appropriated_to": to or (recipients[0]["name"] if recipients else None),
            "biennium_fiscal_years": [2024, 2025], "appropriation_recipients": recipients}


def test_a_bill_to_two_resolvable_bodies_gets_two_joins():
    b = mbill([rec("Legislative Policy and Research Committee", ["9"], [300000]),
               rec("Oregon Department of Administrative Services", ["10"], [500000])])
    plan = build_joins.plan_joins([b], BY_NAME, MIRROR)
    assert [o["das_agency_number"] for _, o in plan["joins"]] == ["143", "107"]
    assert plan["unresolved"] == []


def test_each_join_carries_only_its_own_recipient():
    b = mbill([rec("Legislative Policy and Research Committee", ["9"], [300000]),
               rec("Oregon Department of Administrative Services", ["10"], [500000])])
    plan = build_joins.plan_joins([b], BY_NAME, MIRROR)
    (_, _), (view, _) = plan["joins"]
    assert [r["name"] for r in view["_join_recipients"]] == [
        "Oregon Department of Administrative Services"]
    assert view["_join_recipients"][0]["stated_amounts"] == [500000]


def test_a_recipient_that_does_not_resolve_is_reported_and_does_not_block_the_others():
    """Emergency Board has no registry counterpart. The bill still joins to the body that
    does resolve, and the one that does not is recorded, named, never guessed."""
    b = mbill([rec("Legislative Policy and Research Committee", ["1"], [1]),
               rec("Emergency Board", ["6"], [6000000])])
    plan = build_joins.plan_joins([b], BY_NAME, MIRROR)
    assert len(plan["joins"]) == 1
    assert [u["appropriated_to"] for u in plan["unresolved"]] == ["Emergency Board"]
    assert plan["unresolved"][0]["id"] == b["id"]


def test_a_first_recipient_that_does_not_resolve_no_longer_hides_the_rest():
    """The 2017R1 HB 5006 shape: the Emergency Board comes first, ten bodies follow."""
    b = mbill([rec("Emergency Board", ["1"], [1]),
               rec("Oregon Department of Administrative Services", ["2"], [2])])
    plan = build_joins.plan_joins([b], BY_NAME, MIRROR)
    assert [o["das_agency_number"] for _, o in plan["joins"]] == ["107"]
    assert [u["appropriated_to"] for u in plan["unresolved"]] == ["Emergency Board"]


def test_two_spellings_of_one_body_make_one_join_with_both_recipients():
    b = mbill([rec("Oregon Department of Administrative Services", ["1"], [10]),
               rec("Department of Administrative Services", ["2"], [20])])
    plan = build_joins.plan_joins([b], BY_NAME, MIRROR)
    assert len(plan["joins"]) == 1
    view, _ = plan["joins"][0]
    assert [r["name"] for r in view["_join_recipients"]] == [
        "Oregon Department of Administrative Services", "Department of Administrative Services"]


def test_a_bill_with_no_recipient_list_falls_back_to_appropriated_to():
    """A document written before the field existed: behaves exactly as before."""
    b = {"id": "appropriations-test-hb0009", "enrolled": True,
         "appropriated_to": "Oregon Department of Administrative Services",
         "biennium_fiscal_years": [2024, 2025]}
    plan = build_joins.plan_joins([b], BY_NAME, MIRROR)
    assert [o["das_agency_number"] for _, o in plan["joins"]] == ["107"]


def test_a_bill_naming_no_recipient_at_all_stays_one_unresolved_bill():
    b = {"id": "appropriations-test-hb0010", "enrolled": True, "appropriated_to": None,
         "biennium_fiscal_years": [2024, 2025], "appropriation_recipients": []}
    plan = build_joins.plan_joins([b], BY_NAME, MIRROR)
    assert plan["joins"] == [] and [u["id"] for u in plan["unresolved"]] == [b["id"]]


# ---- build(): the join says what the BILL says (#86) and what it states per recipient (#85)

import re                                                       # noqa: E402

import duckdb                                                   # noqa: E402
import pytest                                                   # noqa: E402
import yaml                                                     # noqa: E402


@pytest.fixture
def mirror_glob(tmp_path, monkeypatch):
    d = tmp_path / "mirror"
    d.mkdir()
    con = duckdb.connect()
    for y in (2024, 2025):
        con.execute(f"copy (select {y}::smallint as fiscal_year, '588' as agency, "
                    f"'ACME' as vendor, 10.00::decimal(18,2) as expense) "
                    f"to '{d / f'expenditures-{y}.parquet'}' (format parquet)")
    con.close()
    monkeypatch.setattr(build_joins, "GLOB", str(d / "*.parquet"))


ELD = org("588", "oregon-department-of-education-early-learning-division",
          "Oregon Department of Education, Early Learning Division",
          oar_name="Oregon Department of Education, Early Learning Division",
          aliases=["Department of Early Learning and Care", "Early Learning Division"])
CW = {"mapping": {"EARLY LEARNING DIV": {"das_agency_number": "588", "basis": "das_number",
                                          "slug": ELD["slug"]}}}


def join_for(fm_recipients, org_=ELD, all_recipients=None, bill_to=None):
    recs = all_recipients or fm_recipients
    b = mbill(recs, to=bill_to)
    b.update(citation="2025 Regular Session House Bill 1", source_url="https://example.invalid/x",
             biennium="ending 2025", sibling_corpus="oregon-legislature",
             sibling_document_id="measure-test-hb0001")
    view = dict(b, appropriated_to=fm_recipients[0]["name"], _join_recipients=fm_recipients)
    con = duckdb.connect()
    try:
        _, text = build_joins.build(view, org_, con, "2026-12-03", CW, mirror=MIRROR)
    finally:
        con.close()
    return yaml.safe_load(text.split("---\n", 2)[1]), text


def test_the_sentence_prints_the_bills_own_words_not_the_registrys_name(mirror_glob):
    _, text = join_for([rec("Department of Early Learning and Care", ["3"], [100])])
    assert "appropriates to **Department of Early Learning and Care**" in text
    assert "appropriates to **Oregon Department of Education" not in text


def test_the_registry_row_is_named_separately_with_the_alias_as_the_basis(mirror_glob):
    _, text = join_for([rec("Department of Early Learning and Care", ["3"], [100])])
    assert "**Oregon Department of Education, Early Learning Division**" in text
    assert "`588`" in text and ELD["slug"] in text
    assert 'lists "Department of Early Learning and Care" as an alias' in text


def test_the_basis_can_be_the_oar_name_or_a_registry_name_or_a_prefix_difference(mirror_glob):
    _, t1 = join_for([rec("Oregon Department of Education, Early Learning Division")])
    assert "is the registry's OAR name for this body" in t1
    _, t2 = join_for([rec("Early Learning Division")])
    assert 'lists "Early Learning Division" as an alias' in t2
    plain = org("588", "s", "State Early Learning Division", oar_name="Early Learning Division")
    _, t3 = join_for([rec("Oregon Early Learning Division")], org_=plain)
    assert "differs only by a leading" in t3 and "Early Learning Division" in t3


def test_it_never_says_a_body_was_renamed_or_is_now_something(mirror_glob):
    """No mirrored source says so; the registry's alias list does not say which name came
    first. The join states the two names and the alias fact, nothing about time."""
    _, text = join_for([rec("Department of Early Learning and Care", ["3"], [100])])
    for word in ("renamed", "formerly", "now called", "known as", "successor", "replaced"):
        assert word not in text.lower()
    assert not re.search(r"\bnow\b", text.lower())


def test_the_join_states_the_amount_of_the_sections_that_name_only_this_recipient(mirror_glob):
    fm, text = join_for([rec("Department of Early Learning and Care", ["3"], [100])])
    assert "Section 3" in text and "$100" in text
    assert fm["bill_recipients"][0]["stated_amounts"] == [100]


def test_a_shared_section_attributes_no_amount_and_says_so(mirror_glob):
    _, text = join_for([rec("Department of Early Learning and Care", ["3"], [], ["3"])])
    assert "names more than one recipient" in text
    assert "attributes no amount" in text


def test_a_recipient_with_no_stated_total_says_the_bill_states_none(mirror_glob):
    _, text = join_for([rec("Department of Early Learning and Care", ["3"], [])])
    assert "states no total amount for this recipient" in text


def test_a_multi_recipient_bill_says_who_else_it_names(mirror_glob):
    mine = rec("Department of Early Learning and Care", ["3"], [100])
    other = rec("Emergency Board", ["6"], [6000000])
    fm, text = join_for([mine], all_recipients=[mine, other])
    assert fm["bill_recipient_count"] == 2
    assert "name 2 recipients" in text and "Emergency Board" in text
    # Not "the bill names 2 recipients in all": only appropriation sentences are read, and
    # the text says which form (oregon-budget#85 review, finding 4).
    assert "recipients in all" not in text
    assert "there is appropriated to <body>" in text


def test_a_single_recipient_bill_does_not_claim_to_have_other_recipients(mirror_glob):
    fm, text = join_for([rec("Department of Early Learning and Care", ["3"], [100])])
    assert fm["bill_recipient_count"] == 1
    assert "recipients in all" not in text


def test_a_legacy_bill_without_sections_states_no_amounts(mirror_glob):
    """A document written before `appropriation_recipients`: no sections, no figures, and
    no sentence pretending otherwise."""
    _, text = join_for([{"name": "Department of Early Learning and Care", "sections": None,
                         "stated_amounts": None, "shared_sections": []}])
    assert "Section" not in text.split("## What this join does and does not say")[0]


# ---- a covered year in which the agency recorded nothing gets no join key (#87) -----------

def join_years(years):
    b = mbill([rec("Department of Early Learning and Care", ["3"], [100])])
    b.update(citation="HB 1", source_url="https://example.invalid/x", biennium="x",
             sibling_corpus="oregon-legislature", sibling_document_id="m",
             biennium_fiscal_years=years)
    view = dict(b, _join_recipients=b["appropriation_recipients"])
    con = duckdb.connect()
    try:
        _, text = build_joins.build(view, ELD, con, "2026-12-03", CW, mirror=MIRROR)
    finally:
        con.close()
    return yaml.safe_load(text.split("---\n", 2)[1]), text


def test_a_year_with_no_spending_rows_has_no_join_key_but_is_still_named(mirror_glob):
    """The mirror holds FY2023 and agency 588 recorded nothing in it (agency 258, created
    in 2022, has no FY2022 rows, and HB 5202 (2022R1) is a 258 join over FY2022-23). A key
    pointing at an expenditure document that does not exist fails `--check` as 'resolves
    nowhere' while the prose calls no spending 'a finding, not an error'."""
    fm, text = join_years([2023, 2024])
    assert [j["key"] for j in fm["joins"]] == ["agency=588;fiscal_year=2024"]
    assert fm["fiscal_years"] == [2023, 2024]              # coverage is the MIRROR's
    assert "no spending" in text.lower() and "FY2023" in text.split("## What this join")[0]
    assert fm["relationships"]["related"][1:] == ["expenditures-588-fy2024"]


# ---- the crosswalk's permitted domain includes every recipient a bill names (#85) ---------

def test_the_crosswalks_bill_domain_includes_recipients_after_the_first(tmp_path):
    import link_agency_registry as lar
    (tmp_path / "a.md").write_text("---\n" + yaml.safe_dump({
        "appropriated_to": "Emergency Board",
        "appropriation_recipients": [{"name": "Emergency Board"},
                                     {"name": "Oregon Board of Psychology"}]}) + "---\nx\n")
    assert lar.bill_names(tmp_path) == {"Emergency Board": 1, "Oregon Board of Psychology": 1}
