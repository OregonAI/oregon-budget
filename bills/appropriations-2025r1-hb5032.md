---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2025r1-hb5032
title: Appropriations in 2025 Regular Session House Bill 5032
doc_type: dataset_doc
citation: 2025 Regular Session House Bill 5032
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB5032/Enrolled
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
  - 2025 Regular Session House Bill 5032
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2025r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-hb5032
sibling_snapshot_id: measure-2025r1-hb5032-enrolled
sibling_source_sha256: 306c6ae92f9e3291997ff1d7cf1ced6e1c8ead97338216ec6decb594a3a315ee
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Public Safety Standards and Training
fund: General Fund
biennium: beginning 2025
biennium_fiscal_years:
- 2026
- 2027
blank_amounts: 0
blank_recipient: false
modifies_prior_appropriations: 0
amends_prior_law: 0
recipients_in_itemization: []
appropriation_recipients:
- name: Department of Public Safety Standards and Training
  sections:
  - '1'
  stated_amounts: []
  shared_sections: []
  biennium: beginning 2025
  biennium_fiscal_years:
  - 2026
  - 2027
amended_sections: []
non_appropriation_sections:
  '2': limitation
  '3': limitation
section_bienniums:
  '1': beginning 2025
  '2': beginning 2025
  '3': beginning 2025
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB5032/Enrolled`.

# Appropriations in 2025 Regular Session House Bill 5032

## At a glance

HB 5032 (2025R1): Appropriates moneys from the General Fund to the Department of Public Safety Standards and Training for specified biennial expenditures.

Parsed context: appropriated to **Department of Public Safety Standards and Training**, out of the **General Fund**, for the biennium **beginning 2025** (fiscal years 2026–2027).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2025r1-hb5032` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Public Safety Standards and Training**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Debt service | $8,789,990 | (1) Debt service .............................. $ 8,789,990 (2) Facilities repairs ....................... $ 1,133,830 |
| 2 | Facilities repairs | $1,133,830 | (2) Facilities repairs ....................... $ 1,133,830 SECTION 2. |

Line items sum to **$9,923,820** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2025, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Operations | $80,728,081 | (1) Operations................................. $ 80,728,081 (2) Public Safety Memorial Fund ... $ 322,411 |
| (2) | Public Safety Memorial Fund | $322,411 | (2) Public Safety Memorial Fund ... $ 322,411 SECTION 3. |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2025, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $7,967,812 | $7,967,812 is established for the biennium beginning July 1, 2025, as the maximum limit  for payment of expenses from federal funds  collected or received by the Department of Public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
