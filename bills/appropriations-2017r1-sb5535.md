---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2017r1-sb5535
title: Appropriations in 2017 Regular Session Senate Bill 5535
doc_type: dataset_doc
citation: 2017 Regular Session Senate Bill 5535
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/SB5535/Enrolled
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
  - 2017 Regular Session Senate Bill 5535
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2017r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2017r1-sb5535
sibling_snapshot_id: measure-2017r1-sb5535-enrolled
sibling_source_sha256: 41c6f53efa79069f1014f4c877c62d4f2259c0e6104c6cba343aa19b41d0e5a7
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Revenue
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
- name: Department of Revenue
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
section_bienniums:
  '1': beginning 2017
  '2': beginning 2017
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/SB5535/Enrolled`.

# Appropriations in 2017 Regular Session Senate Bill 5535

## At a glance

SB 5535 (2017R1): Appropriates moneys from General Fund to Department of Revenue for biennial expenses.

Parsed context: appropriated to **Department of Revenue**, out of the **General Fund**, for the biennium **beginning 2017** (fiscal years 2018–2019).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **2 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2017r1-sb5535` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Revenue**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Administration | $67,377,269 | (1) Administration..........................  $ 67,377,269 (2) Property Tax Division ............... $ 15,226,068 |
| 2 | Property Tax Division | $15,226,068 | (2) Property Tax Division ............... $ 15,226,068 (3) Personal Tax and Compliance |
| 3 | Personal Tax and Compliance Division | $72,322,560 | Division..................................... $ 72,322,560 (4) Business Division ...................... $ 21,537,927 |
| 4 | Business Division | $21,537,927 | (4) Business Division ...................... $ 21,537,927 (5) Nonprofit Housing for |
| 5 | Nonprofit Housing for the Elderly | $3,226,364 | the Elderly ................................ $ 3,226,364 (6) Debt Service.............................. $ 21,296,288 |
| 6 | Debt Service | $21,296,288 | (6) Debt Service.............................. $ 21,296,288 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$200,986,476** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2017, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Administration | $13,059,928 | (1) Administration.......................... $ 13,059,928 (2) Property Tax Division ............... $ 42,989,093 |
| (2) | Property Tax Division | $42,989,093 | (2) Property Tax Division ............... $ 42,989,093 (3) Personal Tax and Compliance |
| (3) | Personal Tax and Compliance Division | $1,649,689 | Division..................................... $ 1,649,689 (4) Business Division ...................... $ 17,138,195 |
| (4) | Business Division | $17,138,195 | (4) Business Division ...................... $ 17,138,195 (5) Marijuana Division.................... $ 4,306,884 |
| (5) | Marijuana Division | $4,306,884 | (5) Marijuana Division.................... $ 4,306,884 (6) Multistate Tax Commission ...... $ 295,488 |
| (6) | Multistate Tax Commission | $295,488 | (6) Multistate Tax Commission ...... $ 295,488 (7) Senior Property Tax Deferral ... $ 32,602,286 |
| (7) | Senior Property Tax Deferral | $32,602,286 | (7) Senior Property Tax Deferral ... $ 32,602,286 (8) Debt Service.............................. $ 1,185,157 |
| (8) | Debt Service | $1,185,157 | (8) Debt Service.............................. $ 1,185,157 SECTION 3. This 2017 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
