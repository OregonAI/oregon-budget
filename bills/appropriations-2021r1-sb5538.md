---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2021r1-sb5538
title: Appropriations in 2021 Regular Session Senate Bill 5538
doc_type: dataset_doc
citation: 2021 Regular Session Senate Bill 5538
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/SB5538/Enrolled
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
  - 2021 Regular Session Senate Bill 5538
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2021r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2021r1-sb5538
sibling_snapshot_id: measure-2021r1-sb5538-enrolled
sibling_source_sha256: 93143d98314f766de192b98af79f06dca593c7732d017eae0bf5e5a10a65ddb0
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Secretary of State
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
- name: Secretary of State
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
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/SB5538/Enrolled`.

# Appropriations in 2021 Regular Session Senate Bill 5538

## At a glance

SB 5538 (2021R1): Appropriates moneys from General Fund to Secretary of State for certain biennial expenses.

Parsed context: appropriated to **Secretary of State**, out of the **General Fund**, for the biennium **beginning 2021** (fiscal years 2022–2023).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2021r1-sb5538` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Secretary of State**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Administrative Services Division | $3,968,263 | Division..................................... $ 3,968,263 (2) Elections Division ..................... $ 10,415,758 |
| 2 | Elections Division | $10,415,758 | (2) Elections Division ..................... $ 10,415,758 (3) Elections Division, |
| 3 | Elections Division, distributions to counties | $879,425 | distributions to counties ........... $ 879,425 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$15,263,446** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2021, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Administrative Services Division | $26,059,329 | Division..................................... $ 26,059,329 (2) Elections Division ..................... $ 1,249,875 |
| (2) | Elections Division | $1,249,875 | (2) Elections Division ..................... $ 1,249,875 (3) Audits Division.......................... $ 26,163,541 |
| (3) | Audits Division | $26,163,541 | (3) Audits Division.......................... $ 26,163,541 (4) Archives Division ...................... $ 9,373,886 |
| (4) | Archives Division | $9,373,886 | (4) Archives Division ...................... $ 9,373,886 (5) Corporation Division................. $ 13,463,179 |
| (5) | Corporation Division | $13,463,179 | (5) Corporation Division................. $ 13,463,179 SECTION 3. Notwithstanding any other law limiting expenditures,  the amount of |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2021, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $5,892,838 | $5,892,838 is  established for the biennium beginning July 1, 2021, as the maximum limit for payment of expenses from federal funds collected or received by the Secretary of State. |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
