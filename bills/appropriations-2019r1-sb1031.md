---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: appropriations-2019r1-sb1031
title: Appropriations in 2019 Regular Session Senate Bill 1031
doc_type: dataset_doc
citation: 2019 Regular Session Senate Bill 1031
issuing_body: Oregon State Legislature
source_url: https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/SB1031/Introduced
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
  - 2019 Regular Session Senate Bill 1031
  related: []
  supersedes: []
tags:
- oregon-budget
- appropriations
- 2019r1
- unreviewed
sibling_corpus: oregon-legislature
sibling_document_id: measure-2019r1-sb1031
sibling_snapshot_id: measure-2019r1-sb1031-introduced
sibling_source_sha256: efbb5938d16ddeef40f088911977e5c29475eb6dba361923d120d0278516a3c6
enrolled: false
bill_text_versions_available:
- Introduced
extraction_status: single-appropriation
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
  stated_amounts:
  - 2000000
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
  '2': null
  '3': null
adjustment_sections: 0
appropriation_adjustment_sections: 0
---

> **NON-AUTHORITATIVE — UNREVIEWED MACHINE EXTRACTION.** Every figure on this
> page was read out of bill prose by a parser and has **not** been checked by
> a person. It is not the text of any bill and must not be quoted as an
> appropriation. The authoritative text is `https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/SB1031/Introduced`.

> **NO ENROLLED DOCUMENT ON FILE.** The legislature mirror has no Enrolled document on file for this measure. The mirror keeps only Introduced and Enrolled documents and drops every other version, so this page does not say how far the bill got, only that no Enrolled document is on file. An Enrolled document means the bill passed both chambers. With no Enrolled document on file, no join to agency spending is built for it. The figures below are read from the mirrored text `measure-2019r1-sb1031-introduced`.

# Appropriations in 2019 Regular Session Senate Bill 1031

## At a glance

The legislature mirror has no Enrolled document on file for this measure. Documents on file (the mirror keeps only Introduced and Enrolled): Introduced. The figures on this page are read from the mirrored text; nothing here says the bill passed.

The measure's title as mirrored: “SB 1031 (2019R1): Appropriates moneys from General Fund to Department of Environmental Quality for deposit in Residential Solid Fuel Heating Air Quality Improvement Fund to fund grants that support community efforts to improve economic development and public health by reducing emissions from solid fuel burning devices that burn wood.”

Parsed context: recipient parsed from the captured text: **Department of Environmental Quality**, out of the **General Fund**, for the biennium **beginning 2019** (fiscal years 2020–2021).

Extraction status: **single-appropriation**. No itemization to reconcile against.

The mirrored text has dollar amounts in **3 separate sections**. Each is reconciled on its own: item numbering restarts per section, so amounts must never be pooled across them.

The full text of this bill lives in the `oregon-legislature` corpus as `measure-2019r1-sb1031` and is referenced, not copied.

## Section 1 — single-appropriation

Recipient named in this section: **Department of Environmental Quality**.

**Stated appropriation**

| Amount | Verbatim source line |
|---:|---|
| $2,000,000 | out of the General Fund, the amount of $2,000,000, to  be deposited in the Residential Solid Fuel Heating Air  Quality Improvement Fund established under ORS 468A.490 for the purpose |

## Section 2 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the fiscal year beginning July 1, 2019, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $1,000,000 | $1,000,000 is established for the fiscal year beginning July 1, 2019,  as the maximum limit for payment of expenses  from fees, moneys or other revenues, including Miscellaneous Receipts, ⚠ this amount appears more than once in the bill |

## Section 3 — single-appropriation

**Expenditure limitation — not an appropriation.** The bill's own words: “is established for the fiscal year beginning July 1, 2020, as the maximum limit for payment of expenses”. It appropriates no money, and the figure is counted in no recipient's total.

| Amount | Verbatim source line |
|---:|---|
| $1,000,000 | $1,000,000 is established for the fiscal year beginning July 1, 2019,  as the maximum limit for payment of expenses  from fees, moneys or other revenues, including Miscellaneous Receipts, ⚠ this amount appears more than once in the bill |

## Curator notes

Summing every dollar figure in an appropriation bill **double-counts**: a bill states an appropriation and then itemizes the same money. The stated appropriation and the line items are separate tables above for exactly that reason, and must never be added together.

The 'purpose' column is a parser's reading of the surrounding prose, not the bill's own words. The verbatim source line beside it is the bill's own words, and is the column to trust.
