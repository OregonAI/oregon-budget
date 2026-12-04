---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2025r1-sb5520
title: Appropriations in 2025 Regular Session Senate Bill 5520
doc_type: dataset_doc
citation: 2025 Regular Session Senate Bill 5520
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SB5520/Enrolled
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
  - 2025 Regular Session Senate Bill 5520
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2025r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-sb5520
sibling_snapshot_id: measure-2025r1-sb5520-enrolled
sibling_source_sha256: e05012bed1d3573338b2bc27728217c06e624377b2c13b109f9b1b9c877cb5b5
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Environmental Quality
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
- name: Department of Environmental Quality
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
  '5': limitation
section_bienniums:
  '1': beginning 2025
  '2': beginning 2025
  '3': beginning 2025
  '5': beginning 2025
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SB5520/Enrolled`.

# Appropriations in 2025 Regular Session Senate Bill 5520

## At a glance

SB 5520 (2025R1): Appropriates moneys from the General Fund to the Department of Environmental Quality for certain biennial expenses.

Parsed context: appropriated to **Department of Environmental Quality**, out of the **General Fund**, for the biennium **beginning 2025** (fiscal years 2026–2027).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **4 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2025r1-sb5520` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Environmental Quality**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Air quality | $26,566,173 | (1) Air quality.................................  $ 26,566,173 (2) Water quality............................  $ 47,345,738 |
| 2 | Water quality | $47,345,738 | (2) Water quality............................  $ 47,345,738 (3) Land quality..............................  $ 2,943,780 |
| 3 | Land quality | $2,943,780 | (3) Land quality..............................  $ 2,943,780 (4) Agency management.................  $ 2,296,337 |
| 4 | Agency management | $2,296,337 | (4) Agency management.................  $ 2,296,337 (5) Debt service ..............................  $ 6,155,503 |
| 5 | Debt service | $6,155,503 | (5) Debt service ..............................  $ 6,155,503 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$85,307,531** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2025, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Air quality | $128,108,307 | (1) Air quality................................. $128,108,307 (2) Water quality ............................ $ 40,413,657 |
| (2) | Water quality | $40,413,657 | (2) Water quality ............................ $ 40,413,657 (3) Land quality.............................. $124,002,267 |
| (3) | Land quality | $124,002,267 | (3) Land quality.............................. $124,002,267 (4) Agency management ................. $ 54,370,073 |
| (4) | Agency management | $54,370,073 | (4) Agency management ................. $ 54,370,073 SECTION 3. Notwithstanding any  other law limiting expenditures, the amount of |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2025, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $7,038,076 | $7,038,076 is established for the biennium beginning July 1, 2025, as the maximum limit  for payment of expenses from lottery moneys allocated from the  Parks and Natural Resources |

## Section 5 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2025, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Air quality | $135,622,777 | (1) Air quality................................. $135,622,777 (2) Water quality ............................ $ 19,083,392 |
| (2) | Water quality | $19,083,392 | (2) Water quality ............................ $ 19,083,392 (3) Land quality.............................. $ 9,828,891 |
| (3) | Land quality | $9,828,891 | (3) Land quality.............................. $ 9,828,891 SECTION 6. This 2025 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
