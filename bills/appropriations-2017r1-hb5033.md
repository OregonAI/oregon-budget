---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2017r1-hb5033
title: Appropriations in 2017 Regular Session House Bill 5033
doc_type: dataset_doc
citation: 2017 Regular Session House Bill 5033
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5033/Enrolled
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
  - 2017 Regular Session House Bill 5033
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2017r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2017r1-hb5033
sibling_snapshot_id: measure-2017r1-hb5033-enrolled
sibling_source_sha256: 52242e52c01eeccc86543a461143306de3a43934fd64548280a111d09f997836
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Public Defense Services Commission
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
- name: Public Defense Services Commission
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
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5033/Enrolled`.

# Appropriations in 2017 Regular Session House Bill 5033

## At a glance

HB 5033 (2017R1): Appropriates moneys from General Fund to Public Defense Services Commission for certain biennial expenses.

Parsed context: appropriated to **Public Defense Services Commission**, out of the **General Fund**, for the biennium **beginning 2017** (fiscal years 2018–2019).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **2 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2017r1-hb5033` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Public Defense Services Commission**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | Appellate Division | $18,194,890 | (1) Appellate Division.....................  $ 18,194,890 (2) Professional services.................  $ 276,304,521 |
| 2 | Professional services | $276,304,521 | (2) Professional services.................  $ 276,304,521 (3) Contract and Business |
| 3 | Contract and Business Services Division | $4,423,808 | Services Division....................... $ 4,423,808 SECTION 2. Notwithstanding any other law limiting  expenditures, the following amounts |

Line items sum to **$298,923,219** — which matches NO stated appropriation in this section.

## Section 2 — subsections-not-itemized

**Amounts in this section are expenditure limitations, not appropriations.** The bill's own words: “are established for the biennium beginning July 1, 2017, as the maximum limits for payment of expenses”. They are counted in no recipient's total and must never be summed with an appropriation or with each other.

| Subsection | Text (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| (1) | Professional services | $4,244,845 | (1) Professional services................. $ 4,244,845 (2) Contract and Business |
| (2) | Contract and Business Services Division | $709,468 | Services Division....................... $ 709,468 SECTION 3. This 2017 Act being necessary for the immediate preservation of the public |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
