---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2019r1-sb5520
title: Appropriations in 2019 Regular Session Senate Bill 5520
doc_type: dataset_doc
citation: 2019 Regular Session Senate Bill 5520
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/SB5520/Enrolled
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
  - 2019 Regular Session Senate Bill 5520
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2019r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2019r1-sb5520
sibling_snapshot_id: measure-2019r1-sb5520-enrolled
sibling_source_sha256: 9df37dfac7fdcdc95620545630d668bb6c0be8ad40ee748fb0edc17e1efa4b40
enrolled: true
bill_text_versions_available:
- Enrolled
- Introduced
extraction_status: items-without-stated-total
appropriated_to: Long Term Care Ombudsman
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
- name: Long Term Care Ombudsman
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
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/SB5520/Enrolled`.

# Appropriations in 2019 Regular Session Senate Bill 5520

## At a glance

SB 5520 (2019R1): Appropriates moneys from General Fund to Long Term Care Ombudsman for biennial expenses.

Parsed context: appropriated to **Long Term Care Ombudsman**, out of the **General Fund**, for the biennium **beginning 2019** (fiscal years 2020–2021).

Extraction status: **items-without-stated-total**. No itemization to reconcile against.

This bill appropriates in **2 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2019r1-sb5520` and is referenced, not copied.

## Section 1 — items-without-stated-total

Recipient named in this section: **Long Term Care Ombudsman**.

**Line items**

| # | Purpose (parsed) | Amount | Verbatim source line |
|---|---|---:|---|
| 1 | General program and services provided to care facility residents | $5,234,413 | care facility residents ............... $ 5,234,413 (2) Public guardian and |
| 2 | Public guardian and conservator program | $1,978,490 | conservator program ................ $ 1,978,490 SECTION 2. |

Line items sum to **$7,212,903** — which matches NO stated appropriation in this section.

## Section 2 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the biennium beginning July 1, 2019, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $853,177 | Notwithstanding any other law limiting expenditures, the amount of  $853,177 is established for the biennium beginning July 1, 2019, as the maximum limit for payment |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
