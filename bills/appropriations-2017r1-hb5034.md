---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2017r1-hb5034
title: Appropriations in 2017 Regular Session House Bill 5034
doc_type: dataset_doc
citation: 2017 Regular Session House Bill 5034
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5034/Enrolled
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
  - 2017 Regular Session House Bill 5034
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2017r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2017r1-hb5034
sibling_snapshot_id: measure-2017r1-hb5034-enrolled
sibling_source_sha256: 3bd53e0a284c50221f31266c407d3d0d951397550e022c86880f62384933e885
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: single-appropriation
appropriated_to: Department of Public Safety Standards and Training
fund: General Fund
biennium: beginning 2017
biennium_fiscal_years:
- 2018
- 2019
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
  - 9795963
  shared_sections: []
  biennium: beginning 2017
  biennium_fiscal_years:
  - 2018
  - 2019
amended_sections: []
non_appropriation_sections:
  '2': limitation
  '3': limitation
section_bienniums:
  '1': beginning 2017
  '2': beginning 2017
  '3': beginning 2017
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5034/Enrolled`.

# Appropriations in 2017 Regular Session House Bill 5034

## At a glance

HB 5034 (2017R1): Appropriates moneys from General Fund to Department of Public Safety Standards and Training for debt service.

Parsed context: appropriated to **Department of Public Safety Standards and Training**, out of the **General Fund**, for the biennium **beginning 2017** (fiscal years 2018–2019).

Extraction status: **single-appropriation**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2017r1-hb5034` and is referenced, not copied.

## Section 1 — single-appropriation

Recipient named in this section: **Department of Public Safety Standards and Training**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $9,795,963 | $9,795,963 for debt service. |

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2017, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Operations | $44,005,650 | (1) Operations................................. $ 44,005,650 (2) Public Safety Memorial Fund ... $ 269,438 |
| (2) | Public Safety Memorial Fund | $269,438 | (2) Public Safety Memorial Fund ... $ 269,438 SECTION 3. |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2017, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $7,543,497 | $7,543,497 is established for the biennium beginning July 1, 2017, as the maximum limit  for payment of expenses from federal funds  collected or received by the Department of Public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
