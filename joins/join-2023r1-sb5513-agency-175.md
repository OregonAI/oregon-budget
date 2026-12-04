---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2023r1-sb5513-agency-175
title: 2023 Regular Session Senate Bill 5513 → agency 175 spending, FY2024–FY2025
doc_type: dataset_doc
citation: 'Join: 2023 Regular Session Senate Bill 5513 to Oregon Agency Expenditures agency 175'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/SB5513/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-175-fy2024
  dataset: expenditures
  key: agency=175;fiscal_year=2024
- document_id: expenditures-175-fy2025
  dataset: expenditures
  key: agency=175;fiscal_year=2025
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2023 Regular Session Senate Bill 5513
  related:
  - appropriations-2023r1-sb5513
  - expenditures-175-fy2024
  - expenditures-175-fy2025
  supersedes: []
tags:
- oregon-budget
- join
- agency-175
- unreviewed
appropriation_document: appropriations-2023r1-sb5513
sibling_corpus: oregon-legislature
sibling_document_id: measure-2023r1-sb5513
agency_code: '175'
agency_registry_slug: commission-on-judicial-fitness-and-disability
agency_registry_basis: das_number
agency_registry_basis_key: JUDICIAL FITNESS & DISABILITY
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Commission on Judicial Fitness and Disability
bill_recipient_count: 1
bill_recipients:
- name: Commission on Judicial Fitness and Disability
  sections:
  - '1'
  stated_amounts: []
  shared_sections: []
  biennium: beginning 2023
  biennium_fiscal_years:
  - 2024
  - 2025
  registry_match:
    matched_on: oar_name
    registry_string: Commission on Judicial Fitness and Disability
    exact: true
biennium: beginning 2023
fiscal_years:
- 2024
- 2025
biennium_to_fiscal_year_assumption: Oregon's fiscal year runs 1 July to 30 June and is named for the calendar
  year it ends in, so a biennium ending 30 June 2025 covers FY2024 and FY2025. This is a stated convention,
  not something the expenditure dataset asserts about itself.
---

> **NON-AUTHORITATIVE — UNREVIEWED.** This document links an appropriation to an
> agency's spending records. The spending figures **do not account for** the
> appropriation — see below. Neither side has been checked by a person.

# 2023 Regular Session Senate Bill 5513 → agency 175

## At a glance

2023 Regular Session Senate Bill 5513 appropriates to **Commission on Judicial Fitness and Disability**, the recipient as the bill words it, for the **biennium beginning 2023**, which on the stated fiscal-year convention covers **FY2024–FY2025**.

The registry body this resolved to is **Commission on Judicial Fitness and Disability** (budget agency code `175`, registry slug `commission-on-judicial-fitness-and-disability`). The bill's wording is the registry's OAR name for this body.

In those fiscal years that agency recorded **$152,159.91** of spending across 65 transactions and 25 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2023r1-sb5513`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Section 1 ("Commission on Judicial Fitness and Disability"): the bill states no total amount for this recipient in the sections that name it (it may itemize; see `appropriations-2023r1-sb5513`).

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2024 | $68,038.35 |
| FY2025 | $84,121.56 |

## Provenance

- Appropriation figures: `appropriations-2023r1-sb5513` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2023r1-sb5513` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `commission-on-judicial-fitness-and-disability` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 175`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `JUDICIAL FITNESS & DISABILITY`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
