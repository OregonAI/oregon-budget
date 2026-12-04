---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2021r1-hb5004
title: Appropriations in 2021 Regular Session House Bill 5004
doc_type: dataset_doc
citation: 2021 Regular Session House Bill 5004
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/HB5004/Enrolled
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
  - 2021 Regular Session House Bill 5004
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2021r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2021r1-hb5004
sibling_snapshot_id: measure-2021r1-hb5004-enrolled
sibling_source_sha256: b90630d369bf3f21de3fee03cf8a780834e7a15ca8f1c1d7b52599d5664867b4
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Corrections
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
- name: Department of Corrections
  sections:
  - '1'
  stated_amounts: []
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
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/HB5004/Enrolled`.

# Appropriations in 2021 Regular Session House Bill 5004

## At a glance

HB 5004 (2021R1): Appropriates moneys from General Fund to Department of Corrections for certain biennial expenses.

Parsed context: appropriated to **Department of Corrections**, out of the **General Fund**, for the biennium **beginning 2021** (fiscal years 2022–2023).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2021r1-hb5004` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Corrections**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Operations and health services | $1,296,947,807 | services .................................  $ 1,296,947,807 (2) Central administration |
| 2 | Central administration and administrative services | $207,918,693 | services .................................  $ 207,918,693 (3) Correctional services ............  $ 80,064,072 |
| 3 | Correctional services | $80,064,072 | (3) Correctional services ............  $ 80,064,072 (4) Community corrections ........  $ 290,147,396 |
| 4 | Community corrections | $290,147,396 | (4) Community corrections ........  $ 290,147,396 (5) Debt service ..........................  $ 96,243,575 |
| 5 | Debt service | $96,243,575 | (5) Debt service ..........................  $ 96,243,575 (6) Capital improvements ...........  $ 3,057,869 |
| 6 | Capital improvements | $3,057,869 | (6) Capital improvements ...........  $ 3,057,869 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$1,974,379,412** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2021, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Operations and health services | $16,358,468 | services ................................. $ 16,358,468 (2) Central administration |
| (2) | Central administration and administrative services | $53,240,720 | services ................................. $ 53,240,720 (3) Correctional services ............ $ 2,475,511 |
| (3) | Correctional services | $2,475,511 | (3) Correctional services ............ $ 2,475,511 (4) Community corrections ........ $ 6,441,863 |
| (4) | Community corrections | $6,441,863 | (4) Community corrections ........ $ 6,441,863 SECTION 3. |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2021, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $4,734,976 | $4,734,976 is  established for the biennium beginning July 1, 2021, as the maximum limit for payment of expenses from federal funds  collected or received by the Department of Cor- |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
