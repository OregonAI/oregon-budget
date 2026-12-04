---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2023r1-hb5034
title: Appropriations in 2023 Regular Session House Bill 5034
doc_type: dataset_doc
citation: 2023 Regular Session House Bill 5034
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/HB5034/Enrolled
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
  - 2023 Regular Session House Bill 5034
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2023r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2023r1-hb5034
sibling_snapshot_id: measure-2023r1-hb5034-enrolled
sibling_source_sha256: 115d7db49b96ac713252b6b6ba48604697c11b7cd656d3e3f385426852b0e2c1
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Revenue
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
- name: Department of Revenue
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
section_bienniums:
  '1': beginning 2023
  '2': beginning 2023
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/HB5034/Enrolled`.

# Appropriations in 2023 Regular Session House Bill 5034

## At a glance

HB 5034 (2023R1): Appropriates moneys from General Fund to Department of Revenue for biennial expenses.

Parsed context: appropriated to **Department of Revenue**, out of the **General Fund**, for the biennium **beginning 2023** (fiscal years 2024–2025).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **2 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2023r1-hb5034` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Revenue**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Administration | $37,630,667 | (1) Administration..........................  $ 37,630,667 (2) Property Tax Division ............... $ 20,902,700 |
| 2 | Property Tax Division | $20,902,700 | (2) Property Tax Division ............... $ 20,902,700 (3) Personal Tax and Compliance |
| 3 | Personal Tax and Compliance Division | $62,494,777 | Division..................................... $ 62,494,777 (4) Business Division ...................... $ 22,902,302 |
| 4 | Business Division | $22,902,302 | (4) Business Division ...................... $ 22,902,302 (5) Collections Division................... $ 34,301,420 |
| 5 | Collections Division | $34,301,420 | (5) Collections Division................... $ 34,301,420 (6) Information Technology |
| 6 | Information Technology Services Division | $45,431,040 | Services Division....................... $ 45,431,040 (7) Debt service and |
| 7 | Debt service and related costs | $2,582,420 | related costs ............................. $ 2,582,420 (8) Nonprofit housing program....... $ 3,639,677 |
| 8 | Nonprofit housing program | $3,639,677 | (8) Nonprofit housing program....... $ 3,639,677 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$229,885,003** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2023, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Administration | $12,780,228 | (1) Administration.......................... $ 12,780,228 (2) Property Tax Division ............... $ 47,731,895 |
| (2) | Property Tax Division | $47,731,895 | (2) Property Tax Division ............... $ 47,731,895 (3) Personal Tax and Compliance |
| (3) | Personal Tax and Compliance Division | $1,489,780 | Division..................................... $ 1,489,780 (4) Business Division ...................... $ 15,077,180 |
| (4) | Business Division | $15,077,180 | (4) Business Division ...................... $ 15,077,180 (5) Collections Division................... $ 18,701,173 |
| (5) | Collections Division | $18,701,173 | (5) Collections Division................... $ 18,701,173 (6) Corporate Division .................... $ 16,470,283 |
| (6) | Corporate Division | $16,470,283 | (6) Corporate Division .................... $ 16,470,283 (7) Information Technology |
| (7) | Information Technology Services Division | $13,750,320 | Services Division....................... $ 13,750,320 (8) Marijuana program ................... $ 4,066,450 |
| (8) | Marijuana program | $4,066,450 | (8) Marijuana program ................... $ 4,066,450 (9) Senior Property Tax |
| (9) | Senior Property Tax Deferral program | $37,001,201 | Deferral program...................... $ 37,001,201 (10) Debt service and |
| (10) | Debt service and related costs | $113,110 | related costs ............................. $ 113,110 SECTION 3. This 2023 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
