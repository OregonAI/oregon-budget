---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2023r1-sb5539-agency-691
title: 2023 Regular Session Senate Bill 5539 → agency 691 spending, FY2024–FY2025
doc_type: dataset_doc
citation: 'Join: 2023 Regular Session Senate Bill 5539 to Oregon Agency Expenditures agency 691'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/SB5539/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-691-fy2024
  dataset: expenditures
  key: agency=691;fiscal_year=2024
- document_id: expenditures-691-fy2025
  dataset: expenditures
  key: agency=691;fiscal_year=2025
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2023 Regular Session Senate Bill 5539
  related:
  - appropriations-2023r1-sb5539
  - expenditures-691-fy2024
  - expenditures-691-fy2025
  supersedes: []
tags:
- oregon-budget
- join
- agency-691
- unreviewed
appropriation_document: appropriations-2023r1-sb5539
sibling_corpus: oregon-legislature
sibling_document_id: measure-2023r1-sb5539
agency_code: '691'
agency_registry_slug: oregon-watershed-enhancement-board
agency_registry_basis: das_number
agency_registry_basis_key: WATERSHED ENH BRD
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Oregon Watershed Enhancement Board
bill_recipient_count: 1
bill_recipients:
- name: Oregon Watershed Enhancement Board
  sections:
  - '1'
  - 1a
  - 1b
  - 1c
  stated_amounts:
  - 1000000
  - 15466689
  - 4240706
  - 3452949
  shared_sections: []
  biennium: beginning 2023
  biennium_fiscal_years:
  - 2024
  - 2025
  registry_match:
    matched_on: oar_name
    registry_string: Oregon Watershed Enhancement Board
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

# 2023 Regular Session Senate Bill 5539 → agency 691

## At a glance

2023 Regular Session Senate Bill 5539 appropriates to **Oregon Watershed Enhancement Board**, the recipient as the bill words it, for the **biennium beginning 2023**, which on the stated fiscal-year convention covers **FY2024–FY2025**.

The registry body this resolved to is **Oregon Watershed Enhancement Board** (budget agency code `691`, registry slug `oregon-watershed-enhancement-board`). The bill's wording is the registry's OAR name for this body.

In those fiscal years that agency recorded **$160,502,251.13** of spending across 712 transactions and 303 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2023r1-sb5539`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Sections 1, 1a, 1b, 1c ("Oregon Watershed Enhancement Board"): the bill states $1,000,000 and $15,466,689 and $4,240,706 and $3,452,949 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2024 | $75,021,868.92 |
| FY2025 | $85,480,382.21 |

## Provenance

- Appropriation figures: `appropriations-2023r1-sb5539` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2023r1-sb5539` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `oregon-watershed-enhancement-board` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 691`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `WATERSHED ENH BRD`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
