"""The unresolved report says what this corpus does not read (oregon-budget#85 review, 2026-12-03).

Section 5 counts, per bill, the sections that raise or lower an earlier appropriation ("is
increased by", "is decreased by"): the form this corpus does not read, so a body whose money in
a bill comes only that way has no join and no unresolved row. Section 6 lists the sections
that restate an earlier Act, and section 7 the recipient sections that state no biennium. Both
are exclusions, and an exclusion nobody can count is a silent omission.

Section 3 now catches a body the registry has by exact name but with no das_agency_number
(Oregon Board of Psychology, 2022R1 HB 5202), which section 4 used to call "no counterpart".
"""
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build_joins                                              # noqa: E402


def write_bill(bills, n, **kw):
    fm = {"id": f"appropriations-2022r1-hb{n:04d}", "enrolled": True,
          "biennium": "ending 2023", "biennium_fiscal_years": [2022, 2023],
          "bill_text_versions_available": ["Enrolled", "Introduced"],
          "appropriated_to": "Test Agency",
          "appropriation_recipients": [
              {"name": "Test Agency", "sections": ["1"], "stated_amounts": [10],
               "shared_sections": [], "biennium": "ending 2023",
               "biennium_fiscal_years": [2022, 2023]}],
          "adjustment_sections": 0, "appropriation_adjustment_sections": 0,
          "amended_sections": [], **kw}
    (bills / f"{fm['id']}.md").write_text("---\n" + yaml.safe_dump(fm) + "---\nbody\n")


REGISTRY = [
    {"slug": "test-agency", "name": "Test Agency", "oar_name": "Test Agency",
     "das_agency_number": "107"},
    {"slug": "mental-health-regulatory-agency", "name": "Mental Health Regulatory Agency",
     "oar_name": "Mental Health Regulatory Agency", "das_agency_number": "108"},
    # The registry row exists, with the statutory name and no das_agency_number of its own.
    {"slug": "mental-health-regulatory-agency-oregon-board-of-psychology",
     "name": "Oregon Board of Psychology",
     "oar_name": "Mental Health Regulatory Agency, Oregon Board of Psychology",
     "aliases": ["Mental Health Regulatory Agency, Oregon Board of Psychology"]},
]


@pytest.fixture
def report(tmp_path, monkeypatch):
    bills = tmp_path / "bills"
    bills.mkdir()
    write_bill(bills, 1, adjustment_sections=3, appropriation_adjustment_sections=2)
    write_bill(bills, 2, amended_sections=[
        {"section": "165", "amends": "Section 275, chapter 669, Oregon Laws 2021, is amended "
                                      "to read", "names": ["Housing and Community Services "
                                                           "Department"]}])
    write_bill(bills, 3, appropriation_recipients=[
        {"name": "Test Agency", "sections": ["1"], "stated_amounts": [10],
         "shared_sections": [], "biennium": "ending 2023",
         "biennium_fiscal_years": [2022, 2023]},
        {"name": "Department of Education", "sections": ["358", "359"],
         "stated_amounts": [99, 285], "shared_sections": [], "biennium": None,
         "biennium_fiscal_years": None}])
    write_bill(bills, 4, adjustment_sections=5, enrolled=False,
               bill_text_versions_available=["Introduced"])
    write_bill(bills, 5, appropriated_to="Oregon Board of Psychology",
               appropriation_recipients=[
                   {"name": "Oregon Board of Psychology", "sections": ["93"],
                    "stated_amounts": [10], "shared_sections": [], "biennium": "ending 2023",
                    "biennium_fiscal_years": [2022, 2023]}])
    monkeypatch.setattr(build_joins, "BILLS", bills)
    root = tmp_path / "out"
    (root / "_meta").mkdir(parents=True)
    monkeypatch.setattr(build_joins, "ROOT", root)
    reg = tmp_path / "agencies.yml"
    reg.write_text(yaml.safe_dump({"organizations": REGISTRY}))
    assert build_joins.unresolved_report(reg) == 0
    return (root / "_meta" / "unresolved-agencies.md").read_text()


def section(text, heading):
    return text.split(heading)[1].split("\n## ")[0]


def test_section_5_counts_the_unread_adjustments_per_enrolled_bill(report):
    sec = section(report, "## 5. ")
    assert "hb0001" in sec and "| 3 | 2 |" in sec
    assert "is increased by" in sec and "not read" in sec
    assert "hb0004" not in sec                         # no Enrolled document: not this report's


def test_section_6_lists_the_sections_that_restate_an_earlier_act_in_the_bills_words(report):
    sec = section(report, "## 6. ")
    assert "hb0002" in sec and "165" in sec
    assert "Section 275, chapter 669, Oregon Laws 2021, is amended to read" in sec
    assert "Housing and Community Services Department" in sec


def test_section_7_lists_recipient_sections_that_state_no_biennium(report):
    sec = section(report, "## 7. ")
    assert "hb0003" in sec and "Department of Education" in sec and "358, 359" in sec


def test_a_body_the_registry_has_by_name_but_with_no_das_number_is_not_no_counterpart(report):
    """Section 4 said "No registry counterpart" for the Oregon Board of Psychology while the
    registry has it by exact name. It belongs in section 3: in the registry, no number."""
    s3 = section(report, "## 3. ")
    s4 = section(report, "## 4. ")
    assert "Oregon Board of Psychology" in s3
    assert "Oregon Board of Psychology" not in s4
