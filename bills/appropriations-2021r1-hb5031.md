---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2021r1-hb5031
title: Appropriations in 2021 Regular Session House Bill 5031
doc_type: dataset_doc
citation: 2021 Regular Session House Bill 5031
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/HB5031/Enrolled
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
  - 2021 Regular Session House Bill 5031
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2021r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2021r1-hb5031
sibling_snapshot_id: measure-2021r1-hb5031-enrolled
sibling_source_sha256: 5962f410f497553e1f34512532bc6d294d7f23e4a3a27bc033a086e471e481c1
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: single-appropriation
appropriated_to: Department of Public Safety Standards and Training
fund: General Fund
biennium: beginning 2021
biennium_fiscal_years:
- 2022
- 2023
blank_amounts: 0
blank_recipient: false
modifies_prior_appropriations: 0
amends_prior_law: 0
recipients_in_itemization: []
appropriation_recipients:
- name: Department of Public Safety Standards and Training
  sections:
  - '1'
  stated_amounts:
  - 9107640
  shared_sections: []
  biennium: beginning 2021
  biennium_fiscal_years:
  - 2022
  - 2023
amended_sections: []
non_appropriation_sections:
  '2': limitation
  '3': limitation
section_bienniums:
  '1': beginning 2021
  '2': beginning 2021
  '3': beginning 2021
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/HB5031/Enrolled`.

# Appropriations in 2021 Regular Session House Bill 5031

## At a glance

HB 5031 (2021R1): Appropriates moneys from General Fund to Department of Public Safety Standards and Training for debt service.

Parsed context: appropriated to **Department of Public Safety Standards and Training**, out of the **General Fund**, for the biennium **beginning 2021** (fiscal years 2022–2023).

Extraction status: **single-appropriation**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2021r1-hb5031` and is referenced, not copied.

## Section 1 — single-appropriation

Recipient named in this section: **Department of Public Safety Standards and Training**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $9,107,640 | $9,107,640 for debt service. |

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2021, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Operations | $53,212,174 | (1) Operations................................. $ 53,212,174 (2) Public Safety Memorial Fund ... $ 291,525 |
| (2) | Public Safety Memorial Fund | $291,525 | (2) Public Safety Memorial Fund ... $ 291,525 SECTION 3. |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2021, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $7,779,643 | $7,779,643 is established for the biennium beginning July 1, 2021, as the maximum limit  for payment of expenses from federal funds  collected or received by the Department of Public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
