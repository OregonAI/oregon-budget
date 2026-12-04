---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2025r1-hb5041
title: Appropriations in 2025 Regular Session House Bill 5041
doc_type: dataset_doc
citation: 2025 Regular Session House Bill 5041
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB5041/Enrolled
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
  - 2025 Regular Session House Bill 5041
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2025r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-hb5041
sibling_snapshot_id: measure-2025r1-hb5041-enrolled
sibling_source_sha256: 6df851941a3afd5f88f2175fea045d58ff6e913f04a8d38587ccfc8af05fa9ed
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Oregon Youth Authority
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
- name: Oregon Youth Authority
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
section_bienniums:
  '1': beginning 2025
  '2': beginning 2025
  '3': beginning 2025
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB5041/Enrolled`.

# Appropriations in 2025 Regular Session House Bill 5041

## At a glance

HB 5041 (2025R1): Appropriates moneys from the General Fund to the Oregon Youth Authority for certain biennial expenses.

Parsed context: appropriated to **Oregon Youth Authority**, out of the **General Fund**, for the biennium **beginning 2025** (fiscal years 2026–2027).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2025r1-hb5041` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Oregon Youth Authority**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Facility programs | $225,358,203 | (1) Facility programs......................  $ 225,358,203 (2) Community programs ...............  $ 105,283,845 |
| 2 | Community programs | $105,283,845 | (2) Community programs ...............  $ 105,283,845 (3) Program support.......................  $ 78,331,647 |
| 3 | Program support | $78,331,647 | (3) Program support.......................  $ 78,331,647 (4) Juvenile crime |
| 4 | Juvenile crime prevention/diversion | $23,411,800 | prevention/diversion..................  $ 23,411,800 (5) Multnomah County gang |
| 5 | Multnomah County gang prevention services | $4,003,392 | prevention services ................... $ 4,003,392 (6) Debt service .............................. $ 26,719,755 |
| 6 | Debt service | $26,719,755 | (6) Debt service .............................. $ 26,719,755 (7) Capital improvements ............... $ 1,625,229 |
| 7 | Capital improvements | $1,625,229 | (7) Capital improvements ............... $ 1,625,229 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$464,733,871** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2025, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Facility programs | $5,322,803 | (1) Facility programs...................... $ 5,322,803 (2) Community programs ............... $ 2,947,699 |
| (2) | Community programs | $2,947,699 | (2) Community programs ............... $ 2,947,699 (3) Program support ....................... $ 90,001 |
| (3) | Program support | $90,001 | (3) Program support ....................... $ 90,001 SECTION 3. Notwithstanding any other law limiting  expenditures, the following amounts |

## Section 3 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2025, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Community programs | $43,341,357 | (1) Community programs ............... $ 43,341,357 (2) Program support ....................... $ 2,376,526 |
| (2) | Program support | $2,376,526 | (2) Program support ....................... $ 2,376,526 SECTION 4. This 2025 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
