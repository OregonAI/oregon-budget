---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2023r1-hb5035
title: Appropriations in 2023 Regular Session House Bill 5035
doc_type: dataset_doc
citation: 2023 Regular Session House Bill 5035
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/HB5035/Enrolled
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
  - 2023 Regular Session House Bill 5035
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2023r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2023r1-hb5035
sibling_snapshot_id: measure-2023r1-hb5035-enrolled
sibling_source_sha256: ccfab895f51e98cf8123eb01064d950a37c024dce540c94c1b77de5a12e99421
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Secretary of State
fund: General Fund
biennium: beginning 2023
biennium_fiscal_years:
- 2024
- 2025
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
  biennium: beginning 2023
  biennium_fiscal_years:
  - 2024
  - 2025
amended_sections: []
non_appropriation_sections:
  '2': limitation
  '3': limitation
section_bienniums:
  '1': beginning 2023
  '2': beginning 2023
  '3': beginning 2023
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/HB5035/Enrolled`.

# Appropriations in 2023 Regular Session House Bill 5035

## At a glance

HB 5035 (2023R1): Appropriates moneys from General Fund to Secretary of State for certain biennial expenses.

Parsed context: appropriated to **Secretary of State**, out of the **General Fund**, for the biennium **beginning 2023** (fiscal years 2024–2025).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2023r1-hb5035` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Secretary of State**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Administrative Services Division | $4,391,744 | Division..................................... $ 4,391,744 (2) Elections Division ..................... $ 13,257,048 |
| 2 | Elections Division | $13,257,048 | (2) Elections Division ..................... $ 13,257,048 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$17,648,792** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2023, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Administrative Services Division | $31,918,485 | Division..................................... $ 31,918,485 (2) Elections Division ..................... $ 1,354,453 |
| (2) | Elections Division | $1,354,453 | (2) Elections Division ..................... $ 1,354,453 (3) Audits Division.......................... $ 28,788,454 |
| (3) | Audits Division | $28,788,454 | (3) Audits Division.......................... $ 28,788,454 (4) Archives Division ...................... $ 11,646,256 |
| (4) | Archives Division | $11,646,256 | (4) Archives Division ...................... $ 11,646,256 (5) Corporation Division................. $ 15,337,044 |
| (5) | Corporation Division | $15,337,044 | (5) Corporation Division................. $ 15,337,044 SECTION 3. Notwithstanding any other law limiting expenditures,  the amount of |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2023, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $5,022,647 | $5,022,647 is  established for the biennium beginning July 1, 2023, as the maximum limit for payment of expenses from federal funds collected or received by the Secretary of State. |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
