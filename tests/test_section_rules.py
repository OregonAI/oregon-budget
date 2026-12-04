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


# ---- second review, finding 1 -------------------------------------------------------------

# 2024R1 SB 5701 section 501, whole. A same-session amendment cites its target as "chapter
# ___" (the Act was not yet chaptered when this one was enrolled).
SB5701_2024_S501 = (
    "SECTION 501. Section 40, chapter ___, Oregon Laws 2024 (Enrolled House Bill 5204), is "
    "amended to read: Sec. 40. (1) In addition to and not in lieu of any other appropriation, "
    "there is appropriated to the Emergency Board, for the biennium ending June 30, 2025, out "
    "of the General Fund, the amount of $4,700,000, to be allocated to the Oregon Health "
    "Authority for payments to employers of behavioral health care providers, as described in "
    "section 20, chapter ___, Oregon Laws 2024 (Enrolled House Bill 4002), following the "
    "submission of requests for required approval [ by] to the Centers for Medicare and "
    "Medicaid Services of the use of Federal Medical Assistance matching funds by the Oregon "
    "Health Authority for this purpose.\n"
    "(2) If any of the moneys appropriated under subsection (1) of this section are not "
    "allocated by the Emergency Board prior to December 1, 2024, the moneys remaining on that "
    "date become available for any purpose for which the Emergency Board lawfully may "
    "allocate funds.\n")


def test_an_amending_section_that_cites_a_blank_chapter_is_still_an_amending_section():
    """SB 5701 (2024) section 501 amends section 40, chapter ___, Oregon Laws 2024. It was
    printed as this bill's $4,700,000 appropriation to the Emergency Board."""
    p = parsed(SB5701_2024_S501)
    assert p["recipients"] == []
    assert [s["kind"] for s in p["sections"]] == ["amends"]
    assert p["amended_sections"][0]["section"] == "501"
    assert p["amended_sections"][0]["names"] == ["Emergency Board"]
    assert p["biennium"] is None


# ---- second review, finding 5: the limitation label quotes the bill, never paraphrases -----

# 2017R1 HB 5016 section 3 and 2019R1 HB 5047 section 4, whole: neither says "maximum limit for
# payment of expenses ... from other revenue", and the second limits a spending account.
HB5016_2017_S3 = (
    "SECTION 3. (1) Notwithstanding any other law limiting expenditures, the amount of "
    "$2,832,533 is established for the biennium beginning July 1, 2017, as the maximum limit "
    "for payment of administrative expenses by the Bureau of Labor and Industries from the "
    "Wage Security Fund.\n"
    "(2) For the biennium beginning July 1, 2017, expenditures by the Bureau of Labor and "
    "Industries for wage claim payments from the Wage Security Fund are not limited.\n")
HB5047_2019_S4 = (
    "SECTION 4. Notwithstanding any other law limiting expenditures, the amount of "
    "$472,740,000 is established for the biennium beginning July 1, 2019, as the maximum "
    "limit for payments of grant-in-aid, program costs and purchased services by the "
    "Department of Education from the Student Investment Account established by section 8, "
    "chapter 122, Oregon Laws 2019 (Enrolled House Bill 3427).\n")
# 2023R1 SB 5503 wording for federal funds, cut to one sentence.
FEDERAL_LIMIT = (
    "SECTION 5. Notwithstanding any other law limiting expenditures, the amount of $1,000 is "
    "established for the biennium beginning July 1, 2023, as the maximum limit for payment of "
    "expenses from federal funds collected or received by the Commission for the Blind.\n")


def limitation_paragraph(text):
    _, body = page(text)
    return body.split("**Expenditure limitation")[1].split("\n\n")[0]


def test_the_limitation_label_does_not_say_where_the_money_comes_from():
    for text in (HB5016_2017_S3, HB5047_2019_S4, FEDERAL_LIMIT):
        para = limitation_paragraph(text)
        assert para.startswith(" — not an appropriation") or "not an appropriation" in para
        assert "other revenue" not in para
        assert "payment of expenses\" from" not in para


def test_the_limitation_description_is_the_bills_own_words():
    para = limitation_paragraph(HB5016_2017_S3)
    assert "is established for the biennium beginning July 1, 2017, as the maximum limit for " \
        "payment of administrative expenses by the Bureau of Labor and Industries" in para
    para = limitation_paragraph(HB5047_2019_S4)
    assert "maximum limit for payments of grant-in-aid" in para
    para = limitation_paragraph(FEDERAL_LIMIT)
    assert "as the maximum limit for payment of expenses" in para
    assert "federal funds" not in para


def test_a_limitation_sections_line_items_are_described_in_the_sections_words():
    text = ("SECTION 2. Notwithstanding any other law limiting expenditures, the following "
            "amounts are established for the biennium beginning July 1, 2017, as the maximum "
            "limits for payment of expenses from fees, moneys or other revenues, collected or "
            "received by the Oregon Department of Administrative Services, for the following "
            "purposes:\n"
            "(1) Chief Operating Office .............. $ 19,412,859\n"
            "(2) Chief Financial Office ............... $ 14,074,569\n")
    _, body = page(text)
    assert "as the maximum limits for payment of expenses" in body
    assert "from other revenue" not in body


# ---- second review, finding 3: the page claims only what it read ---------------------------

TWO_RECIPIENTS = SB5701_S121 + (
    "SECTION 122. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Department of Revenue, for the biennium beginning July 1, 2023, out "
    "of the General Fund, the amount of $10.\n"
    "SECTION 123. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Department of Justice, for the biennium beginning July 1, 2023, out "
    "of the General Fund, the amount of $20.\n")


def test_a_multi_recipient_page_does_not_claim_to_name_every_recipient():
    """SB 5701 (2024) page said "This bill names 15 recipients" and carried 264 unread "is
    increased by" sections naming others. The sentence says what was read and what was not."""
    _, body = page(TWO_RECIPIENTS)
    assert "This bill names" not in body and "names **" not in body
    assert ("2 recipients are named in the appropriation sections this page reads" in body)
    assert "Adjustment sections" in body and "are not read: 1 on this bill" in body
    assert "**Department of Revenue** (section 122" in body


def test_a_not_enrolled_page_says_the_same_about_the_mirrored_text():
    _, body = page(TWO_RECIPIENTS, versions=("Introduced",))
    assert "This bill names" not in body
    assert "2 recipients are named in the appropriation sections this page reads" in body


def test_a_limitation_adjustment_is_counted_though_it_is_not_of_an_appropriation():
    """HB 5006 (2017) section 54 (1) DECREASES a limitation by $16,707,354: an adjustment
    section, but not an adjustment to an "appropriation made to" a body."""
    p = parsed(HB5006_2017_S54)
    assert p["adjustment_sections"] == 1
    assert p["appropriation_adjustment_sections"] == 0


# ---- second review, finding 6: rules the first fix pass left untested ----------------------

def test_a_body_named_only_in_the_digest_is_not_a_recipient():
    """2019R1 SB 894's digest reads "Makes continuing appropriation to Water Resources
    Department for purpose of issuing grants ..." ahead of "SECTION 1.": text that is not law.
    CONSTRUCTED: the real section 1 also appropriates to that body, so it could not show the
    rule; here the section appropriates to another body and the digest's must not appear."""
    text = ("80th OREGON LEGISLATIVE ASSEMBLY--2019 Regular Session Senate Bill 894 SUMMARY "
            "Makes continuing appropriation to Water Resources Department for purpose of "
            "issuing grants for capital costs. A BILL FOR AN ACT Relating to capital "
            "construction projects involving dams. Be It Enacted by the People of the State "
            "of Oregon:\n"
            "SECTION 1. There is appropriated to the Department of Revenue, out of the "
            "General Fund, the amount of $44,000,000 for the purpose of issuing grants.\n")
    assert [r["name"] for r in recipients(text)] == ["Department of Revenue"]
    assert parsed(text)["appropriated_to"] == "Department of Revenue"


# One section, two bienniums, a figure under each. CONSTRUCTED from the wording of 2023R1 HB
# 5019 sections 9 and 10 (no section in the mirror states two bienniums today, measured over all
# 740 documents), so the rule that each figure takes its OWN biennium is pinned here.
TWO_BIENNIUMS_ONE_SECTION = (
    "SECTION 9. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Oregon Department of Emergency Management, for the biennium ending "
    "June 30, 2023, out of the General Fund, the amount of $923,925 for the coordination of "
    "efforts to address homelessness. In addition, for the biennium beginning July 1, 2023, "
    "out of the General Fund, the amount of $722,631 for the same purpose.\n")


def test_each_figure_of_one_section_takes_the_biennium_stated_before_it():
    by = {e["biennium"]: e for e in recipients(TWO_BIENNIUMS_ONE_SECTION)}
    assert set(by) == {"ending 2023", "beginning 2023"}
    assert by["ending 2023"]["stated_amounts"] == [923925]
    assert by["beginning 2023"]["stated_amounts"] == [722631]
    assert by["ending 2023"]["biennium_fiscal_years"] == [2022, 2023]
    assert by["beginning 2023"]["biennium_fiscal_years"] == [2024, 2025]


def test_a_biennium_stated_only_after_the_figure_is_the_figures_biennium():
    text = ("SECTION 2. There is appropriated to the Department of Revenue, out of the General "
            "Fund, the amount of $10 for the biennium beginning July 1, 2023.\n")
    (rev,) = recipients(text)
    assert rev["biennium"] == "beginning 2023" and rev["stated_amounts"] == [10]


def test_an_amending_sentence_inside_an_appropriating_section_does_not_make_it_amending():
    """Only a section that OPENS with the amending phrase restates an earlier Act. CONSTRUCTED:
    a later subsection says "Section 275, chapter 669, Oregon Laws 2021, is amended to read"
    (no section of the mirror does), and the section still appropriates."""
    text = ("SECTION 4. In addition to and not in lieu of any other appropriation, there is "
            "appropriated to the Department of Revenue, for the biennium beginning July 1, "
            "2023, out of the General Fund, the amount of $10.\n"
            "(2) Section 275, chapter 669, Oregon Laws 2021, is amended to read: Sec. 275. "
            "There is appropriated to the Department of Justice, for the biennium beginning "
            "July 1, 2021, out of the General Fund, the amount of $3,000,000.\n")
    p = parsed(text)
    assert p["amended_sections"] == []
    assert p["sections"][0]["kind"] == "appropriation"
    assert "Department of Revenue" in [r["name"] for r in p["recipients"]]
