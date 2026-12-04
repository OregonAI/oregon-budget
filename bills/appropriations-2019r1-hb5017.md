---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2019r1-hb5017
title: Appropriations in 2019 Regular Session House Bill 5017
doc_type: dataset_doc
citation: 2019 Regular Session House Bill 5017
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/HB5017/Enrolled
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
  - 2019 Regular Session House Bill 5017
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2019r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2019r1-hb5017
sibling_snapshot_id: measure-2019r1-hb5017-enrolled
sibling_source_sha256: abc0dff55abd1cc61b02bb91595c3b1f8d26c5d0566d716d0838f4acaf762546
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Department of Environmental Quality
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
- name: Department of Environmental Quality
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
  '3': limitation
  '5': limitation
section_bienniums:
  '1': beginning 2019
  '2': beginning 2019
  '3': beginning 2019
  '5': beginning 2019
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/HB5017/Enrolled`.

# Appropriations in 2019 Regular Session House Bill 5017

## At a glance

HB 5017 (2019R1): Appropriates moneys from General Fund to Department of Environmental Quality for certain biennial expenses.

Parsed context: appropriated to **Department of Environmental Quality**, out of the **General Fund**, for the biennium **beginning 2019** (fiscal years 2020–2021).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **4 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2019r1-hb5017` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Department of Environmental Quality**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Air quality | $15,935,712 | (1) Air quality.................................  $ 15,935,712 (2) Water quality............................  $ 29,384,466 |
| 2 | Water quality | $29,384,466 | (2) Water quality............................  $ 29,384,466 (3) Land quality..............................  $ 926,189 |
| 3 | Land quality | $926,189 | (3) Land quality..............................  $ 926,189 (4) Agency management.................  $ 547,017 |
| 4 | Agency management | $547,017 | (4) Agency management.................  $ 547,017 (5) Debt service ..............................  $ 5,690,130 |
| 5 | Debt service | $5,690,130 | (5) Debt service ..............................  $ 5,690,130 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$52,483,514** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2019, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Air quality | $84,180,459 | (1) Air quality................................. $ 84,180,459 (2) Water quality ............................ $ 28,034,871 |
| (2) | Water quality | $28,034,871 | (2) Water quality ............................ $ 28,034,871 (3) Land quality.............................. $ 73,056,816 |
| (3) | Land quality | $73,056,816 | (3) Land quality.............................. $ 73,056,816 (4) Agency management ................. $ 32,926,755 |
| (4) | Agency management | $32,926,755 | (4) Agency management ................. $ 32,926,755 SECTION 3. Notwithstanding any other law limiting expenditures,  the amount of |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2019, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $5,332,415 | $5,332,415 is  established for the biennium beginning July 1, 2019, as the maximum limit for payment of expenses from lottery  moneys allocated from the Parks and Natural Resources |

## Section 5 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2019, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Air quality | $10,263,869 | (1) Air quality................................. $ 10,263,869 (2) Water quality ............................ $ 11,709,372 |
| (2) | Water quality | $11,709,372 | (2) Water quality ............................ $ 11,709,372 (3) Land quality.............................. $ 7,550,884 |
| (3) | Land quality | $7,550,884 | (3) Land quality.............................. $ 7,550,884 SECTION 6. This 2019 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
