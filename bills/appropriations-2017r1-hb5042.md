---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2017r1-hb5042
title: Appropriations in 2017 Regular Session House Bill 5042
doc_type: dataset_doc
citation: 2017 Regular Session House Bill 5042
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5042/Enrolled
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
  - 2017 Regular Session House Bill 5042
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2017r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2017r1-hb5042
sibling_snapshot_id: measure-2017r1-hb5042-enrolled
sibling_source_sha256: 3b37cc17da13eefbc2135812856706a19e2de0093eac79440bc70d203d7cc672
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Oregon Youth Authority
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
- name: Oregon Youth Authority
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
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5042/Enrolled`.

# Appropriations in 2017 Regular Session House Bill 5042

## At a glance

HB 5042 (2017R1): Appropriates moneys from General Fund to Oregon Youth Authority for certain biennial expenses.

Parsed context: appropriated to **Oregon Youth Authority**, out of the **General Fund**, for the biennium **beginning 2017** (fiscal years 2018–2019).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2017r1-hb5042` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Oregon Youth Authority**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Operations | $276,284,696 | (1) Operations.................................  $ 276,284,696 (2) Juvenile crime |
| 2 | Juvenile crime prevention/diversion | $18,509,485 | prevention/diversion..................  $ 18,509,485 (3) Multnomah County |
| 3 | Multnomah County gang services | $3,552,991 | gang services ............................  $ 3,552,991 (4) East Metro Gang |
| 4 | East Metro Gang Enforcement Team | $1,930,958 | Enforcement Team ................... $ 1,930,958 (5) Debt service .............................. $ 9,368,467 |
| 5 | Debt service | $9,368,467 | (5) Debt service .............................. $ 9,368,467 (6) Capital improvements ............... $ 772,725 |
| 6 | Capital improvements | $772,725 | (6) Capital improvements ............... $ 772,725 SECTION 2. Notwithstanding any  other law limiting expenditures, the amount of |

Line items sum to **$310,419,322** — which matches NO stated appropriation in this section.

## Section 2 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2017, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $11,029,866 | $11,029,866 is  established for the biennium beginning July 1, 2017, as the maximum limit for payment of  expenses from fees, moneys or other revenues, including Miscellaneous Receipts, |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2017, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $37,385,204 | $37,385,204 is established for the biennium beginning July 1, 2017, as the maximum limit  for payment of  expenses from federal funds collected or received by the Oregon Youth Author- |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
