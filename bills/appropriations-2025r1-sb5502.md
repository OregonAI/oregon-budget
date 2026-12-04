---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2025r1-sb5502
title: Appropriations in 2025 Regular Session Senate Bill 5502
doc_type: dataset_doc
citation: 2025 Regular Session Senate Bill 5502
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SB5502/Enrolled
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
  - 2025 Regular Session Senate Bill 5502
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2025r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-sb5502
sibling_snapshot_id: measure-2025r1-sb5502-enrolled
sibling_source_sha256: 15f78ece4cbc3a8f2ef592e936226b285733c7bb6d7f698cef109438cac44e65
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: State Department of Agriculture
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
- name: State Department of Agriculture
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
  '4': limitation
section_bienniums:
  '1': beginning 2025
  '2': beginning 2025
  '3': beginning 2025
  '4': beginning 2025
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SB5502/Enrolled`.

# Appropriations in 2025 Regular Session Senate Bill 5502

## At a glance

SB 5502 (2025R1): Appropriates moneys from the General Fund to the State Department of Agriculture for certain biennial expenses.

Parsed context: appropriated to **State Department of Agriculture**, out of the **General Fund**, for the biennium **beginning 2025** (fiscal years 2026–2027).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **4 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2025r1-sb5502` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **State Department of Agriculture**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Administrative and support services | $4,743,342 | services ..................................... $ 4,743,342 (2) Food safety ............................... $ 15,565,451 |
| 2 | Food safety | $15,565,451 | (2) Food safety ............................... $ 15,565,451 (3) Natural resources ..................... $ 14,924,863 |
| 3 | Natural resources | $14,924,863 | (3) Natural resources ..................... $ 14,924,863 (4) Market access ........................... $ 5,967,036 |
| 4 | Market access | $5,967,036 | (4) Market access ........................... $ 5,967,036 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$41,200,692** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2025, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Administrative and support services | $14,193,611 | services ..................................... $ 14,193,611 (2) Food safety ............................... $ 30,876,527 |
| (2) | Food safety | $30,876,527 | (2) Food safety ............................... $ 30,876,527 (3) Natural resources ..................... $ 28,555,096 |
| (3) | Natural resources | $28,555,096 | (3) Natural resources ..................... $ 28,555,096 (4) Market access ........................... $ 25,122,844 |
| (4) | Market access | $25,122,844 | (4) Market access ........................... $ 25,122,844 SECTION 3. Notwithstanding any  other law limiting expenditures, the amount of |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2025, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $9,925,046 | $9,925,046 is established for the biennium beginning July 1, 2025, as the maximum limit  for payment of expenses from lottery moneys allocated from the  Parks and Natural Resources |

## Section 4 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2025, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Food safety | $2,506,120 | (1) Food safety ............................... $ 2,506,120 Enrolled Senate Bill 5502 (SB 5502-A) Page 1 |
| (2) | Natural resources | $9,555,644 | (2) Natural resources ..................... $ 9,555,644 (3) Market access ........................... $ 11,681,964 |
| (3) | Market access | $11,681,964 | (3) Market access ........................... $ 11,681,964 SECTION 5. This 2025 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
