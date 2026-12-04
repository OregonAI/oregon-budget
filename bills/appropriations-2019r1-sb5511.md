---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2019r1-sb5511
title: Appropriations in 2019 Regular Session Senate Bill 5511
doc_type: dataset_doc
citation: 2019 Regular Session Senate Bill 5511
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/SB5511/Enrolled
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
  - 2019 Regular Session Senate Bill 5511
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2019r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2019r1-sb5511
sibling_snapshot_id: measure-2019r1-sb5511-enrolled
sibling_source_sha256: 1fed16d12ca05af46d21bb2fc48571fb58d79cc1b83ae490b98841508ec108ae
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: single-appropriation
appropriated_to: State Department of Geology and Mineral Industries
fund: General Fund
biennium: beginning 2019
biennium_fiscal_years:
- 2020
- 2021
blank_amounts: 0
blank_recipient: false
modifies_prior_appropriations: 2
amends_prior_law: 0
recipients_in_itemization: []
appropriation_recipients:
- name: State Department of Geology and Mineral Industries
  sections:
  - '1'
  stated_amounts:
  - 2559795
  shared_sections: []
  biennium: beginning 2019
  biennium_fiscal_years:
  - 2020
  - 2021
amended_sections: []
non_appropriation_sections:
  '2': limitation
  '3': limitation
section_bienniums:
  '1': beginning 2019
  '2': beginning 2019
  '3': beginning 2019
adjustment_sections: 2
appropriation_adjustment_sections: 1
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/SB5511/Enrolled`.

# Appropriations in 2019 Regular Session Senate Bill 5511

## At a glance

SB 5511 (2019R1): Appropriates moneys from General Fund to State Department of Geology and Mineral Industries for biennial expenses.

Parsed context: appropriated to **State Department of Geology and Mineral Industries**, out of the **General Fund**, for the biennium **beginning 2019** (fiscal years 2020–2021).

Extraction status: **single-appropriation**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2019r1-sb5511` and is referenced, not copied.

## Section 1 — single-appropriation

Recipient named in this section: **State Department of Geology and Mineral Industries**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $2,559,795 | $2,559,795 for operations of the department. |

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2019, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Geologic survey | $1,325,690 | (1) Geologic survey......................... $ 1,325,690 (2) Mined land reclamation ............ $ 1,521,476 |
| (2) | Mined land reclamation | $1,521,476 | (2) Mined land reclamation ............ $ 1,521,476 SECTION 3. Notwithstanding any  other law limiting expenditures, the amount of |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2019, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $2,922,365 | $2,922,365 is established for the biennium beginning July 1, 2019, as the maximum limit  for payment of expenses from federal funds other than those described  in section 2 of this 2019 |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
