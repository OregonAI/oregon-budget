---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2025r1-sb5518
title: Appropriations in 2025 Regular Session Senate Bill 5518
doc_type: dataset_doc
citation: 2025 Regular Session Senate Bill 5518
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SB5518/Enrolled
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
  - 2025 Regular Session Senate Bill 5518
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2025r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-sb5518
sibling_snapshot_id: measure-2025r1-sb5518-enrolled
sibling_source_sha256: 4405b4860d5895ae4b12fd73bdbac10d072a81d1180fed4dc9b5561751026683
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: State Department of Energy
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
- name: State Department of Energy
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
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SB5518/Enrolled`.

# Appropriations in 2025 Regular Session Senate Bill 5518

## At a glance

SB 5518 (2025R1): Appropriates moneys from the General Fund to the State Department of Energy for certain biennial expenses.

Parsed context: appropriated to **State Department of Energy**, out of the **General Fund**, for the biennium **beginning 2025** (fiscal years 2026–2027).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2025r1-sb5518` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **State Department of Energy**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Energy planning and innovation | $10,441,447 | innovation................................. $ 10,441,447 (2) Energy development services .... $ 4,250,388 |
| 2 | Energy development services | $4,250,388 | (2) Energy development services .... $ 4,250,388 (3) Nuclear safety and |
| 3 | Nuclear safety and emergency response | $179,870 | emergency response .................. $ 179,870 (4) Administrative services ............ $ 979,574 |
| 4 | Administrative services | $979,574 | (4) Administrative services ............ $ 979,574 SECTION 2. Notwithstanding any other law limiting expenditures,  the amount of |

Line items sum to **$15,851,279** — which matches NO stated appropriation in this section.

## Section 2 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2025, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $105,948,313 | $105,948,313 is established for the biennium beginning July 1, 2025, as the  maximum limit for payment of  expenses from fees, moneys or other revenues, including Miscellaneous Receipts, |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2025, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $79,074,786 | $79,074,786 is established for the biennium beginning July 1, 2025, as the maximum limit for payment of expenses from federal funds collected  or received by the State Department of |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
