---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2025r1-hb5047
title: Appropriations in 2025 Regular Session House Bill 5047
doc_type: dataset_doc
citation: 2025 Regular Session House Bill 5047
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB5047/Enrolled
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
  - 2025 Regular Session House Bill 5047
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2025r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-hb5047
sibling_snapshot_id: measure-2025r1-hb5047-enrolled
sibling_source_sha256: 45a02c0d6a7de52d277742354dee9281517f090bf4c285584ba7bc22350ce85f
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: single-appropriation
appropriated_to: Department of Education
fund: General Fund
biennium: ending 2025
biennium_fiscal_years:
- 2024
- 2025
blank_amounts: 0
blank_recipient: false
modifies_prior_appropriations: 0
amends_prior_law: 0
recipients_in_itemization: []
appropriation_recipients:
- name: Department of Education
  sections:
  - '1'
  stated_amounts:
  - 35000000
  shared_sections: []
  biennium: ending 2025
  biennium_fiscal_years:
  - 2024
  - 2025
- name: Department of Education
  sections:
  - '3'
  stated_amounts:
  - 47000000
  shared_sections: []
  biennium: beginning 2025
  biennium_fiscal_years:
  - 2026
  - 2027
amended_sections: []
non_appropriation_sections:
  '2': limitation
  '4': limitation
section_bienniums:
  '1': ending 2025
  '2': ending 2025
  '3': beginning 2025
  '4': beginning 2025
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB5047/Enrolled`.

# Appropriations in 2025 Regular Session House Bill 5047

## At a glance

HB 5047 (2025R1): Appropriates moneys from the General Fund to the Department of Education and limits expenditures from the Summer Learning Grant Program Fund.

Parsed context: appropriated to **Department of Education**, out of the **General Fund**, its sections state more than one biennium: **ending 2025** (fiscal years 2024–2025); **beginning 2025** (fiscal years 2026–2027).

Extraction status: **single-appropriation**. No itemization to reconcile against.

This bill appropriates in **4 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2025r1-hb5047` and is referenced, not copied.

## Section 1 — single-appropriation

Recipient named in this section: **Department of Education**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $35,000,000 | General Fund, the amount of $35,000,000, for deposit into the  Summer Learning Grant Pro- gram Fund established by  section 3, chapter ___, Oregon Laws 2025 (Enrolled House Bill |

## Section 2 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium ending June 30, 2025, as the maximum limit for payment of expenses by the Department of Education”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $12,000,000 | $12,000,000 is established for the biennium ending June 30,  2025, as the maximum limit for payment of expenses by the Department of Education from the Summer Learning Grant |

## Section 3 — single-appropriation

Recipient named in this section: **Department of Education**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $47,000,000 | General Fund, the amount of $47,000,000, for deposit into the  Summer Learning Grant Pro- gram Fund established by  section 3, chapter ___, Oregon Laws 2025 (Enrolled House Bill |

## Section 4 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2025, as the maximum limit for payment of expenses by the Department of Education”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $70,000,000 | $70,000,000 is established for the biennium beginning July 1, 2025, as the maximum limit  for payment of expenses by the Department of Education from the Summer Learning Grant |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
