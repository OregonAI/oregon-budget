"""Each line item carries the recipient of ITS section (oregon-budget#85 review, finding 5).

`_meta/line-items.json` gave every line item of a bill the bill's FIRST recipient: 2017R1 HB
5006's $1,895,000 Bradshaw Drop Irrigation Canal project (section 4, "appropriated to the Oregon
Department of Administrative Services") was exported as `appropriated_to: "Emergency Board"`
(section 1). A consumer grouping items by `appropriated_to` attributed ODAS's money to the
Emergency Board. Where a section names exactly one recipient the item carries it; where it names
several, or none, the field is null with a reason. The existing field names stay.

Sections 1, 4 and 118 are copied from the mirror's 2017R1 HB 5006. Section 900 below is
CONSTRUCTED: once lettered sections are split, no section of the mirror names two recipients, so
the shared-section case has no real text to copy (its sentences are HB 5006's own shape).
"""
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_story_exports as exports                           # noqa: E402
from test_section_rules import page                             # noqa: E402

HB5006_2017 = (
    "SECTION 1. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Emergency Board, for the biennium beginning July 1, 2017, out of the "
    "General Fund, the amount of $50,000,000 for the purposes for which the Emergency Board "
    "lawfully may allocate funds.\n"
    "SECTION 4. In addition to and not in lieu of any other appropriation, there are "
    "appropriated to the Oregon Department of Administrative Services, for the biennium "
    "beginning July 1, 2017, out of the General Fund, the following amounts for the following "
    "purposes:\n"
    "(1) Bradshaw Drop Irrigation Canal project ............ $ 1,895,000\n"
    "(2) Medford Holly Theatre restoration ................................ $ 1,000,000\n"
    "SECTION 118. Notwithstanding any other law limiting expenditures, the limitation on "
    "expenditures established by section 1 (1), chapter 375, Oregon Laws 2017 (Enrolled Senate "
    "Bill 5537), for the biennium beginning July 1, 2017, as the maximum limit for payment of "
    "expenses from fees, moneys or other revenues, including Miscellaneous Receipts, but "
    "excluding lottery funds and federal funds, collected or received by the Department of "
    "State Lands, is increased by the following amounts, for the following purposes:\n"
    "(1) Payment of costs associated with custodial forest management contract for Elliott "
    "State Forest........................................ $ 1,608,930\n"
    "(2) Fire protection patrol Assessments for the Elliott State Forest "
    ".............................. $ 608,000\n"
    "SECTION 900. In addition to and not in lieu of any other appropriation, there is "
    "appropriated to the Department of Revenue, for the biennium beginning July 1, 2017, out "
    "of the General Fund, the amount of $5, and there is appropriated to the Judicial "
    "Department, for the biennium beginning July 1, 2017, out of the General Fund, the amount "
    "of $6, to be expended as follows:\n"
    "(1) Both together ............ $ 11\n")


@pytest.fixture
def items(tmp_path, monkeypatch):
    fm, body = page(HB5006_2017)
    (tmp_path / "appropriations-2017r1-hb5006.md").write_text(
        "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n" + body)
    monkeypatch.setattr(exports, "BILLS", tmp_path)
    return {i["amount_usd"]: i for i in exports.build_line_items()["items"]}


def test_a_line_item_carries_the_recipient_of_its_own_section(items):
    bradshaw = items[1895000]
    assert bradshaw["appropriated_to"] == "Oregon Department of Administrative Services"
    assert bradshaw["section"] == "4" and bradshaw["section_kind"] == "appropriation"
    assert bradshaw["section_recipients"] == ["Oregon Department of Administrative Services"]
    assert bradshaw["appropriated_to_reason"] is None


def test_an_item_whose_section_names_several_recipients_has_none_and_says_why(items):
    both = items[11]
    assert both["appropriated_to"] is None
    assert both["section_recipients"] == ["Department of Revenue", "Judicial Department"]
    assert "more than one recipient" in both["appropriated_to_reason"]


def test_an_item_of_a_section_that_appropriates_nothing_has_none_and_says_why(items):
    """Section 118 raises a limitation: no recipient is read from it and it is no
    appropriation, so the first recipient of the bill must not stand in."""
    elliott = items[1608930]
    assert elliott["appropriated_to"] is None
    assert elliott["section_kind"] == "adjustment"
    assert "raises or lowers" in elliott["appropriated_to_reason"]


def test_the_existing_fields_are_unchanged_in_name(items):
    row = items[1895000]
    for field in ("bill_id", "session", "biennium", "appropriated_to", "extraction_status",
                  "bill_enrolled", "human_reviewed", "n", "purpose", "amount_text",
                  "amount_usd", "verbatim"):
        assert field in row
