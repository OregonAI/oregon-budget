---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2020s3-sb5731
title: Appropriations in 2020 3rd Special Session Senate Bill 5731
doc_type: dataset_doc
citation: 2020 3rd Special Session Senate Bill 5731
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2020S3/Downloads/MeasureDocument/SB5731/Enrolled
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
  - 2020 3rd Special Session Senate Bill 5731
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2020s3
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2020s3-sb5731
sibling_snapshot_id: measure-2020s3-sb5731-enrolled
sibling_source_sha256: f399488604f89c7a16ef1823bd54c6dcbf05795e0c0259bab26f7b78d7176b1a
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: multiple-totals-no-itemization
appropriated_to: Emergency Board
fund: General Fund
biennium: ending 2021
biennium_fiscal_years:
- 2020
- 2021
blank_amounts: 0
blank_recipient: false
modifies_prior_appropriations: 0
amends_prior_law: 0
recipients_in_itemization: []
appropriation_recipients:
- name: Emergency Board
  sections:
  - '1'
  - '2'
  - '3'
  stated_amounts:
  - 100000000
  - 400000000
  - 100000000
  shared_sections: []
  biennium: ending 2021
  biennium_fiscal_years:
  - 2020
  - 2021
- name: Housing and Community Services Department
  sections:
  - '4'
  stated_amounts:
  - 150000000
  - 50000000
  shared_sections: []
  biennium: ending 2021
  biennium_fiscal_years:
  - 2020
  - 2021
amended_sections: []
non_appropriation_sections: {}
section_bienniums:
  '1': ending 2021
  '2': ending 2021
  '3': ending 2021
  '4': ending 2021
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2020S3/Downloads/MeasureDocument/SB5731/Enrolled`.

# Appropriations in 2020 3rd Special Session Senate Bill 5731

## At a glance

SB 5731 (2020S3): Appropriates moneys from General Fund to Emergency Board for allocations during current biennium.

Parsed context: first of 2 recipients named: **Emergency Board**, out of the **General Fund**, for the biennium **ending 2021** (fiscal years 2020–2021).

Extraction status: **multiple-totals-no-itemization**. No itemization to reconcile against.

2 recipients are named in the appropriation sections this page reads: **Emergency Board** (sections 1, 2, 3, biennium ending 2021); **Housing and Community Services Department** (section 4, biennium ending 2021). Adjustment sections ("is increased by" / "is decreased by") are not read: 0 on this bill. Each section below says which recipient it names. Where one section names more than one recipient, the parsed text does not divide its amounts between them.

This bill appropriates in **4 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2020s3-sb5731` and is referenced, not copied.

## Section 1 — single-appropriation

Recipient named in this section: **Emergency Board**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $100,000,000 | Fund, the amount of $100,000,000 for the purposes  for which the Emergency Board lawfully may allocate funds. ⚠ this amount appears more than once in the bill |

## Section 2 — single-appropriation

Recipient named in this section: **Emergency Board**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $400,000,000 | Fund, the amount of $400,000,000, to be allocated for the state’s response  to the COVID-19 pandemic public health emergency. |

## Section 3 — single-appropriation

Recipient named in this section: **Emergency Board**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $100,000,000 | Fund, the amount of $100,000,000, to be allocated for the state’s wildfire recovery, prevention and preparedness activities. |

## Section 4 — multiple-totals-no-itemization

Recipient named in this section: **Housing and Community Services Department**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $150,000,000 | 30, 2021, out of the General Fund,  the amount of $150,000,000, to provide distributions under section 2, chapter , Oregon Laws 2020 (third special session) (Enrolled House Bill |
| $50,000,000 | of the General Fund, the amount of $50,000,000, to provide distributions under section 3, chapter |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
