---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2019r1-hb5033
title: Appropriations in 2019 Regular Session House Bill 5033
doc_type: dataset_doc
citation: 2019 Regular Session House Bill 5033
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/HB5033/Enrolled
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
  - 2019 Regular Session House Bill 5033
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2019r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2019r1-hb5033
sibling_snapshot_id: measure-2019r1-hb5033-enrolled
sibling_source_sha256: 5d50b7a5479dcd85f248b0732c8fdebf9b02ac1b9571f68592296e4102ed7352
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Revenue
fund: General Fund
biennium: beginning 2019
biennium_fiscal_years:
- 2020
- 2021
blank_amounts: 0
blank_recipient: false
modifies_prior_appropriations: 0
amends_prior_law: 0
recipients_in_itemization: []
appropriation_recipients:
- name: Department of Revenue
  sections:
  - '1'
  stated_amounts: []
  shared_sections: []
  biennium: beginning 2019
  biennium_fiscal_years:
  - 2020
  - 2021
amended_sections: []
non_appropriation_sections:
  '2': limitation
section_bienniums:
  '1': beginning 2019
  '2': beginning 2019
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/HB5033/Enrolled`.

# Appropriations in 2019 Regular Session House Bill 5033

## At a glance

HB 5033 (2019R1): Appropriates moneys from General Fund to Department of Revenue for biennial expenses.

Parsed context: appropriated to **Department of Revenue**, out of the **General Fund**, for the biennium **beginning 2019** (fiscal years 2020–2021).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **2 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2019r1-hb5033` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Revenue**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Administration | $29,682,894 | (1) Administration..........................  $ 29,682,894 (2) Property Tax Division ............... $ 17,735,223 |
| 2 | Property Tax Division | $17,735,223 | (2) Property Tax Division ............... $ 17,735,223 (3) Personal Tax and Compliance |
| 3 | Personal Tax and Compliance Division | $80,145,888 | Division..................................... $ 80,145,888 (4) Business Division ...................... $ 23,595,685 |
| 4 | Business Division | $23,595,685 | (4) Business Division ...................... $ 23,595,685 (5) Corporate Division .................... $ 1 |
| 5 | Corporate Division | $1 | (5) Corporate Division .................... $ 1 (6) Information Technology |
| 6 | Information Technology Services Division | $41,612,257 | Services Division....................... $ 41,612,257 (7) Nonprofit Housing program ...... $ 3,348,966 |
| 7 | Nonprofit Housing program | $3,348,966 | (7) Nonprofit Housing program ...... $ 3,348,966 (8) Debt service and |
| 8 | Debt service and related costs | $15,066,620 | related costs ............................. $ 15,066,620 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$211,187,534** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2019, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Administration | $8,045,265 | (1) Administration..........................  $ 8,045,265 (2) Property Tax Division ............... $ 43,773,022 |
| (2) | Property Tax Division | $43,773,022 | (2) Property Tax Division ............... $ 43,773,022 (3) Personal Tax and Compliance |
| (3) | Personal Tax and Compliance Division | $1,856,993 | Division..................................... $ 1,856,993 (4) Business Division ...................... $ 11,936,908 |
| (4) | Business Division | $11,936,908 | (4) Business Division ...................... $ 11,936,908 (5) Collections Division................... $ 13,385,580 |
| (5) | Collections Division | $13,385,580 | (5) Collections Division................... $ 13,385,580 (6) Corporate Division .................... $ 1 |
| (6) | Corporate Division | $1 | (6) Corporate Division .................... $ 1 (7) Information Technology |
| (7) | Information Technology Services Division | $7,046,683 | Services Division....................... $ 7,046,683 (8) Marijuana program ................... $ 4,466,442 |
| (8) | Marijuana program | $4,466,442 | (8) Marijuana program ................... $ 4,466,442 (9) Senior Property Tax |
| (9) | Senior Property Tax Deferral program | $33,773,047 | Deferral program...................... $ 33,773,047 (10) Core systems replacement ........ $ 535,000 |
| (10) | Core systems replacement | $535,000 | (10) Core systems replacement ........ $ 535,000 (11) Debt service and |
| (11) | Debt service and related costs | $1,237,830 | related costs ............................. $ 1,237,830 SECTION 3. This 2019 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
