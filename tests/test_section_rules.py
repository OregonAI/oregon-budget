"""What a section of a bill says decides what a recipient may be credited with
(oregon-budget#85 review, 2026-12-03: findings 1-3).

A join is a factual claim that a named bill appropriated a stated amount to a named agency for
a stated biennium. Three kinds of sentence look like that claim and are not it:

  B1  an EXPENDITURE LIMITATION ("the amount of $N is established ... as the maximum limit for
      payment of expenses") caps what an agency may spend of other revenue; it appropriates
      nothing;
  B2  a section states its OWN biennium, which is not the bill's first one;
  B3  a section that "is amended to read" restates an EARLIER Act's appropriation; the bill
      appropriates nothing new by it.

Every fixture below is the real text of the bill named, copied from the oregon-legislature
mirror and reflowed the way the extractor reflows it (page footers dropped). Offline.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import extract_appropriations as ex                             # noqa: E402

# 2017R1 HB 5006 section 54: three limitations and ONE appropriation (subsection (4)).
HB5006_2017_S54 = (
    "SECTION 54. (1) Notwithstanding any other law limiting expenditures, the limitation on "
    "expenditures established by section 2 (1), chapter ___, Oregon Laws 2017 (Enrolled House "
    "Bill 5013), for the biennium beginning July 1, 2017, as the maximum limit for payment of "
    "expenses from fees, moneys or other revenues, including Miscellaneous Receipts and "
    "including reimbursements from federal service agreements, but excluding lottery funds and "
    "federal funds not described in section 2, chapter ___, Oregon Laws 2017 (Enrolled House "
    "Bill 5013), collected or received by the Judicial Department, is decreased by $16,707,354 "
    "for operations.\n"
    "(2) Notwithstanding any other law limiting expenditures, the amount of $17,942,354 is "
    "established for the biennium beginning July 1, 2017, as the maximum limit for payment of "
    "expenses from fees, moneys or other revenues, including Miscellaneous Receipts and "
    "including reimbursements from federal service agreements, but excluding lottery funds and "
    "federal funds not described in this subsection, collected or received by the Judicial "
    "Department for the State Court Technology Fund.\n"
    "(3) Notwithstanding any other law limiting expenditures, the amount of $195,200,000 is "
    "established for the biennium beginning July 1, 2017, as the maximum limit for payment of "
    "expenses from fees, moneys or other revenues, including Miscellaneous Receipts and "
    "including reimbursements from federal service agreements, but excluding lottery funds and "
    "federal funds not described in this subsection, collected or received by the Judicial Department for the Oregon Courthouse "
    "Capital Construction and Improvement Fund.\n"
    "(4) In addition to and not in lieu of any other appropriation, there is appropriated to "
    "the Judicial Department, for the biennium beginning July 1, 2017, out of the General "
    "Fund, the amount of $1,200,000 for a grant to Clackamas County for county courthouse "
    "replacement planning.\n")

def recipients(text):
    return ex.parse_bill(text, text.splitlines())["recipients"]


def test_an_expenditure_limitation_is_not_an_appropriation_figure_for_the_recipient():
    """HB 5006 section 54 states $17,942,354 and $195,200,000 as maximum limits for payment
    of expenses. Only $1,200,000 is appropriated. The join printed all three under "the bill
    states ... for this recipient alone"."""
    (judicial,) = recipients(HB5006_2017_S54)
    assert judicial["name"] == "Judicial Department"
    assert judicial["stated_amounts"] == [1200000]


def test_a_recipient_named_only_where_a_section_sets_a_limitation_gets_no_credit():
    """No bill in the mirror has this shape today (measured over all 740), so the sentence is
    the real HB 5006 section 54 (2) wording with the only name in it moved into the sentence
    as a mention. The rule is that a section credits a recipient only if it appropriates."""
    text = ("SECTION 3. Notwithstanding any other law limiting expenditures, the amount of "
            "$17,942,354 is established for the biennium beginning July 1, 2017, as the "
            "maximum limit for payment of expenses from fees, moneys or other revenues, "
            "collected or received by the Judicial Department from moneys appropriated to "
            "the Judicial Department, for the State Court Technology Fund.\n")
    assert recipients(text) == []


# 2025R1 HB 5006 section 165, whole. It rewords a 2021 grant; it appropriates nothing in 2025.
HB5006_2025_S165 = (
    "SECTION 165. Section 275, chapter 669, Oregon Laws 2021, is amended to read: Sec. 275. "
    "In addition to and not in lieu of any other appropriation, there is appropriated to the "
    "Housing and Community Services Department, for the biennium beginning July 1, 2021, out "
    "of the General Fund, the amount of $3,000,000 for one or more grants to nonprofit "
    "organizations for the following purposes [ of] in Lane County, with a preference for "
    "Springfield, Oregon:\n"
    "(1) Developing, purchasing and placing manufactured homes in a manufactured dwelling "
    "park; or\n"
    "(2) Developing or improving infrastructure for a manufactured dwelling park [ in "
    "Springfield, Oregon]. NOTE: Sections 166 to 168 were deleted. Subsequent sections were "
    "not renumbered.\n")


def parsed(text):
    return ex.parse_bill(text, text.splitlines())


def test_a_section_that_amends_an_earlier_acts_appropriation_names_no_recipient():
    """HB 5006 (2025) section 165 restates section 275, chapter 669, Oregon Laws 2021. The
    join built from it said the 2025 bill appropriates $3,000,000 to Housing and Community
    Services for the biennium beginning 2025. The money is the 2021 Act's."""
    p = parsed(HB5006_2025_S165)
    assert p["recipients"] == []
    assert p["amended_sections"] == [
        {"section": "165",
         "amends": "Section 275, chapter 669, Oregon Laws 2021, is amended to read",
         "names": ["Housing and Community Services Department"]}]


def test_an_amending_section_does_not_hide_the_bills_own_appropriations():
    text = HB5006_2025_S165 + (
        "SECTION 166. There is appropriated to the Department of Revenue, for the biennium "
        "beginning July 1, 2025, out of the General Fund, the amount of $10.\n")
    p = parsed(text)
    assert [r["name"] for r in p["recipients"]] == ["Department of Revenue"]
    assert p["recipients"][0]["stated_amounts"] == [10]


# 2023R1 HB 5019: the bill's first biennium is "ending June 30, 2023" (section 1), but the
# Department of Human Services is appropriated to only for "the biennium beginning July 1,
# 2023" (section 16), and Housing and Community Services and Emergency Management are
# appropriated to for BOTH bienniums, in different sections. Sections 1, 2, 9, 10 and 16, whole.
HB5019_2023 = (
    "SECTION 1. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Housing and Community Services Department, for the biennium ending "
    "June 30, 2023, out of the General Fund, the amount of $7,386,826 for homelessness "
    "prevention services delivered through the Oregon Eviction Diversion and Prevention and "
    "Eviction Prevention Rapid Response programs.\n"
    "SECTION 2. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Housing and Community Services Department, for the biennium "
    "beginning July 1, 2023, out of the General Fund, the amount of $26,213,174 for "
    "homelessness prevention services delivered through the Oregon Eviction Diversion and "
    "Prevention and Eviction Prevention Rapid Response programs.\n"
    "SECTION 9. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Oregon Department of Emergency Management, for the biennium ending "
    "June 30, 2023, out of the General Fund, the amount of $923,925 for the coordination of "
    "efforts to address homelessness in designated homelessness emergency areas as part of "
    "the activation of the State of Oregon Emergency Operations Plan.\n"
    "SECTION 10. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Oregon Department of Emergency Management, for the biennium "
    "beginning July 1, 2023, out of the General Fund, the amount of $722,631 for the "
    "coordination of efforts to address homelessness in designated homelessness emergency "
    "areas as part of the activation of the State of Oregon Emergency Operations Plan.\n"
    "SECTION 16. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Department of Human Services, for the biennium beginning July 1, "
    "2023, out of the General Fund, the amount of $12,500,000 for the purpose of awarding "
    "grants to increase access by youth experiencing homelessness to shelter facilities, "
    "outreach, culturally specific services and mental health or substance abuse services and "
    "to strengthen partnerships with host home programs and other transitional housing "
    "options.\n")


def test_a_recipient_is_credited_with_the_biennium_its_own_section_states():
    r = {(e["name"], e["biennium"]): e for e in recipients(HB5019_2023)}
    dhs = r[("Department of Human Services", "beginning 2023")]
    assert dhs["biennium_fiscal_years"] == [2024, 2025]
    assert dhs["stated_amounts"] == [12500000] and dhs["sections"] == ["16"]
    assert not any(name == "Department of Human Services" and b == "ending 2023"
                   for name, b in r)


def test_one_recipient_in_two_bienniums_is_one_entry_per_biennium():
    """Housing's $7,386,826 belongs to the biennium ending June 30, 2023 and its
    $26,213,174 to the one beginning July 1, 2023. One total would be $33,600,000 for neither."""
    hcs = [e for e in recipients(HB5019_2023)
           if e["name"] == "Housing and Community Services Department"]
    assert [(e["biennium_fiscal_years"], e["sections"], e["stated_amounts"]) for e in hcs] == [
        ([2022, 2023], ["1"], [7386826]), ([2024, 2025], ["2"], [26213174])]


def through_the_pipeline(lines):
    """What main() does to a snapshot: margin numbers out, page furniture out of the PARSING
    text only, reflowed, parsed against the untouched lines."""
    raw = ex.strip_margin("\n".join(lines))
    return ex.parse_bill(ex.reflow(ex.strip_page_furniture(raw)), raw)


# 2023R1 SB 5506 section 76 as the snapshot has it: the Enrolled footer sits INSIDE "for the
# biennium beginning / July 1, 2023".
SB5506_S76 = [
    "SECTION 76. In addition to and  not in lieu of any other appropriation, there is appro-",
    "priated to the Oregon Department of Administrative  Services, for the biennium beginning",
    "Enrolled Senate Bill 5506 (SB 5506-A) Page 9",
    "July 1, 2023, out of the General Fund, the amount of $500,000, for  distribution to Oregon",
    "Worker Relief for payments to individuals  who provide interpretation services of "
    "languages",
    "that are the national languages of  small countries from which local populations have emi-",
    "grated, languages spoken by small ethnic minority groups or languages spoken by  "
    "indigenous",
    "groups.",
]


def test_a_page_footer_inside_the_biennium_phrase_does_not_hide_the_biennium():
    (das,) = through_the_pipeline(SB5506_S76)["recipients"]
    assert das["biennium"] == "beginning 2023"
    assert das["biennium_fiscal_years"] == [2024, 2025]
    assert das["stated_amounts"] == [500000]


def test_beginning_on_a_date_is_a_biennium_too():
    """2021R1 HB 3281: "for the biennium beginning on July 1, 2021" (and a blank amount)."""
    text = ("SECTION 1. In addition to and not in lieu of any other appropriation, there is "
            "appropriated to the State Parks and Recreation Department, for the biennium "
            "beginning on July 1, 2021, out of the General Fund, the amount of $ , to "
            "complete development of the Oregon Coast Trail.\n")
    (parks,) = recipients(text)
    assert parks["biennium_fiscal_years"] == [2022, 2023]


def test_a_period_is_not_a_biennium_and_the_section_is_credited_with_none():
    """2022R1 HB 5202 section 358 appropriates "for the period beginning on the effective date
    of this 2022 Act and ending January 1, 2023". No biennium is stated, so none is
    guessed from the bill's first one."""
    text = ("SECTION 358. In addition to and not in lieu of any other appropriation, there is "
            "appropriated to the Department of Education, for the period beginning on the "
            "effective date of this 2022 Act and ending January 1, 2023, out of the General "
            "Fund, the amount of $99,714,661 for grants to school districts and education "
            "service districts for summer learning and enrichment programs for students in "
            "kindergarten through grade 12.\n")
    (edu,) = recipients(text)
    assert edu["biennium"] is None and edu["biennium_fiscal_years"] is None
    assert edu["sections"] == ["358"] and edu["stated_amounts"] == [99714661]


# 2024R1 SB 5701 sections 121 and 121a (cut after the first item of 121a).
SB5701_S121 = (
    "SECTION 121. Notwithstanding any other provision of law, the General Fund appropriation "
    "made to the Oregon Business Development Department by section 2 (5), chapter 475, "
    "Oregon Laws 2023, for the biennium ending June 30, 2025, for infrastructure, for a Sweet "
    "Home wastewater treatment plant upgrade, is decreased by $3,500,000, for a budget "
    "realignment.\n"
    "SECTION 121a. Section 2, chapter 475, Oregon Laws 2023, is amended to read: Sec. 2. In "
    "addition to and not in lieu of any other appropriation, there are appropriated to the "
    "Oregon Business Development Department, for the biennium beginning July 1, 2023, out of "
    "the General Fund, for infrastructure, the following amounts for the following purposes:\n"
    "(1) Rivoli theater restoration ............... $ 750,000\n")


def test_a_lettered_section_is_its_own_section():
    """"SECTION 121a." followed "SECTION 121." and was read as part of it, so the amending
    section's recipient and its 2023 biennium were attributed to section 121."""
    p = parsed(SB5701_S121)
    assert p["recipients"] == []
    assert [a["section"] for a in p["amended_sections"]] == ["121a"]


# ---- the bill's own page --------------------------------------------------------------

def page(text, versions=("Enrolled", "Introduced")):
    import yaml
    measure = {"id": "measure-2017r1-hb5006", "citation": "2017 Regular Session House Bill 5006",
               "title": "HB 5006 (2017R1): test", "source_url": "https://example.invalid/x",
               "snapshot_id": "measure-2017r1-hb5006-enrolled", "session": "2017R1",
               "versions": list(versions)}
    p = parsed(text)
    doc = ex.build_doc(measure, p, ex.reconcile(p), "0" * 64, "2026-12-03",
                       closed_sessions=frozenset({"2017R1"}))
    return yaml.safe_load(doc.split("---\n", 2)[1]), doc.split("---\n", 2)[2]


def test_the_page_shows_a_limitation_apart_and_says_it_is_not_an_appropriation():
    _, body = page(HB5006_2017_S54)
    appropriation = body.split("**Stated appropriation**")[1].split("**Expenditure limitation")[0]
    limitation = body.split("**Expenditure limitation")[1]
    assert "$1,200,000" in appropriation
    assert "$17,942,354" not in appropriation and "$195,200,000" not in appropriation
    assert "$17,942,354" in limitation and "$195,200,000" in limitation
    assert "is established for the biennium beginning July 1, 2017, as the maximum limit" \
        in limitation
    assert "appropriates no money" in limitation


def test_the_page_says_an_amending_section_is_not_a_new_appropriation():
    fm, body = page(HB5006_2025_S165)
    assert "Section 275, chapter 669, Oregon Laws 2021, is amended to read" in body
    assert "not an appropriation by this bill" in body
    assert fm["amended_sections"][0]["section"] == "165"
    assert fm["appropriation_recipients"] == []
    assert "appropriated to **Housing and Community Services Department**" not in body


def test_the_bills_first_biennium_is_not_read_out_of_an_amended_earlier_acts_text():
    """The only biennium in HB 5006 (2025) section 165 is the 2021 Act's own."""
    fm, _ = page(HB5006_2025_S165)
    assert fm["biennium"] is None and fm["biennium_fiscal_years"] is None


def test_adjustments_to_earlier_appropriations_are_counted_not_read():
    """SB 5701 section 121 lowers an earlier appropriation by $3,500,000: the form "the
    General Fund appropriation made to X ... is decreased by". The extractor does not read it
    as a recipient; it counts it, so the unread part of a bill can be measured."""
    fm, _ = page(SB5701_S121)
    assert fm["adjustment_sections"] == 1
    assert fm["appropriation_adjustment_sections"] == 1


def test_a_limitation_section_is_labelled_for_what_it_is_in_the_page():
    """2017R1 HB 5002 section 2, the itemized form: "the following amounts are established ...
    as the maximum limits for payment of expenses". Cut after its first two items."""
    text = ("SECTION 2. Notwithstanding any other law limiting expenditures, the following "
            "amounts are established for the biennium beginning July 1, 2017, as the maximum "
            "limits for payment of expenses from fees, moneys or other revenues, including "
            "Miscellaneous Receipts and federal funds received from charges, but excluding "
            "lottery funds and federal funds not described in this section, collected or "
            "received by the Oregon Department of Administrative Services, for the following "
            "purposes:\n"
            "(1) Chief Operating Office .............. $ 19,412,859\n"
            "(2) Chief Financial Office ............... $ 14,074,569\n")
    p = parsed(text)
    assert p["sections"][0]["kind"] == "limitation"
    assert p["recipients"] == []
    _, body = page(text)
    assert "expenditure limitations, not appropriations" in body
    assert "Other amounts in this section" not in body
