---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2017r1-hb5039
title: Appropriations in 2017 Regular Session House Bill 5039
doc_type: dataset_doc
citation: 2017 Regular Session House Bill 5039
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5039/Enrolled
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
  - 2017 Regular Session House Bill 5039
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2017r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2017r1-hb5039
sibling_snapshot_id: measure-2017r1-hb5039-enrolled
sibling_source_sha256: e855431cbf2b80001d00fa324877aedbc6774993a0af4b209078f687226fcd29
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Veterans’ Affairs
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
- name: Department of Veterans’ Affairs
  sections:
  - '1'
  stated_amounts: []
  shared_sections: []
  biennium: beginning 2017
  biennium_fiscal_years:
  - 2018
  - 2019
amended_sections: []
non_appropriation_sections:
  '2': limitation
  '3': limitation
  '4': limitation
section_bienniums:
  '1': beginning 2017
  '2': beginning 2017
  '3': beginning 2017
  '4': beginning 2017
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5039/Enrolled`.

# Appropriations in 2017 Regular Session House Bill 5039

## At a glance

HB 5039 (2017R1): Appropriates moneys from General Fund to Department of Veterans' Affairs for certain biennial expenses.

Parsed context: appropriated to **Department of Veterans’ Affairs**, out of the **General Fund**, for the biennium **beginning 2017** (fiscal years 2018–2019).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **4 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2017r1-hb5039` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Veterans’ Affairs**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | services provided by the Department of Veterans’ Affairs | $5,576,273 | Veterans’ Affairs ...................... $ 5,576,273 (2) For payments to counties |
| 2 | payments to counties pursuant to ORS 406.462 | $1,805,571 | pursuant to ORS 406.462 ........... $ 1,805,571 (3) For payments to veterans’ |
| 3 | payments to veterans’ service organizations pursuant to ORS 406.310 | $118,156 | pursuant to ORS 406.310 ........... $ 118,156 (4) For debt service ........................ $ 1,017,323 ⚠ |
| 4 | debt service | $1,017,323 | (4) For debt service ........................ $ 1,017,323 SECTION 2. |

Line items sum to **$8,517,323** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2017, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | services provided by the Department of Veterans’ Affairs | $5,846,015 | Veterans’ Affairs ...................... $ 5,846,015 (2) For payments to counties |
| (2) | payments to counties pursuant to ORS 406.462 | $6,904,151 | pursuant to ORS 406.462 ........... $ 6,904,151 (3) For payments to veterans’ |
| (3) | payments to veterans’ service organizations pursuant to ORS 406.310 | $118,156 | pursuant to ORS 406.310 ........... $ 118,156 (4) For debt service ........................ $ 1,017,323 |

## Section 3 — subsections-not-itemized

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2017, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $100,457,558 | $100,457,558 is established for the biennium beginning July 1, 2017, as the  maximum limit for payment of expenses from fees, moneys or other revenues, including Miscellaneous Receipts |

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “is established for the biennium beginning July 1, 2017, as the maximum limit for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Notwithstanding any other law limiting expenditures, the amount of | $100,457,558 | $100,457,558 is established for the biennium beginning July 1, 2017, as the  maximum limit for payment of expenses from fees, moneys or other revenues, including Miscellaneous Receipts |

## Section 4 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2017, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $500,000 | SECTION 4. Notwithstanding any other law limiting expenditures, the amount of  $500,000 is established for the biennium beginning July 1, 2017, as the maximum limit for payment |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
