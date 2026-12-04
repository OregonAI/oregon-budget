---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2024s1-sb5801
title: Appropriations in 2024 1st Special Session Senate Bill 5801
doc_type: dataset_doc
citation: 2024 1st Special Session Senate Bill 5801
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2024S1/Downloads/MeasureDocument/SB5801/Enrolled
source_format: pdf
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2024 1st Special Session Senate Bill 5801
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2024s1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2024s1-sb5801
sibling_snapshot_id: measure-2024s1-sb5801-enrolled
sibling_source_sha256: e0d7113b9904ca060497e362fc8cf6cab66e19f8fcbd19ee87f043b26ad14932
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: single-appropriation
appropriated_to: State Forestry Department
fund: General Fund
biennium: ending 2025
biennium_fiscal_years:
- 2024
- 2025
blank_amounts: 0
blank_recipient: false
modifies_prior_appropriations: 6
amends_prior_law: 0
recipients_in_itemization: []
appropriation_recipients:
- name: State Forestry Department
  sections:
  - '3'
  stated_amounts:
  - 109368186
  shared_sections: []
  biennium: ending 2025
  biennium_fiscal_years:
  - 2024
  - 2025
amended_sections: []
non_appropriation_sections:
  '2': adjustment
  '6': limitation
section_bienniums:
  '2': ending 2025
  '3': ending 2025
  '6': ending 2025
adjustment_sections: 6
appropriation_adjustment_sections: 4
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2024S1/Downloads/MeasureDocument/SB5801/Enrolled`.

# Appropriations in 2024 1st Special Session Senate Bill 5801

## At a glance

SB 5801 (2024S1): Appropriates moneys from the General Fund to the State Forestry Department.

Parsed context: appropriated to **State Forestry Department**, out of the **General Fund**, for the biennium **ending 2025** (fiscal years 2024–2025).

Extraction status: **single-appropriation**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2024s1-sb5801` and is referenced, not copied.

## Section 2 — subsections-not-itemized

This section raises or lowers an earlier appropriation or limitation ("is increased by" / "is decreased by"). The amounts below are adjustments to an amount another Act set, not an appropriation by this bill, and are counted for no recipient.

**Other amounts in this section** — separate statutory provisions (a further appropriation, a spending cap, an expenditure limitation). They are **not** components of the appropriation above and must never be summed with it or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | chapter 453, Oregon Laws 2023, for the biennium ending June 30, 2025, for fire protection, is increased by | $82,131,814 | the biennium ending June 30, 2025, for fire protection, is increased  by $82,131,814, for net large fire costs associated with the 2024 fire season. |

## Section 3 — single-appropriation

Recipient named in this section: **State Forestry Department**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $109,368,186 | General Fund, the amount of $109,368,186, for deposit into  the State Forestry Department Cash Flow Repayment Fund established under ORS 526.122, for cash flow purposes. |

## Section 6 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium ending June 30, 2025, as the maximum limit for payment of expenses by the State Forestry Department”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $109,368,186 | General Fund, the amount of $109,368,186, for deposit into  the State Forestry Department Cash Flow Repayment Fund established under ORS 526.122, for cash flow purposes. ⚠ this amount appears more than once in the bill |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
