---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2023r1-hb5019-agency-914
title: 2023 Regular Session House Bill 5019 → agency 914 spending, FY2022–FY2023
doc_type: dataset_doc
citation: 'Join: 2023 Regular Session House Bill 5019 to Oregon Agency Expenditures agency 914'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/HB5019/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-914-fy2022
  dataset: expenditures
  key: agency=914;fiscal_year=2022
- document_id: expenditures-914-fy2023
  dataset: expenditures
  key: agency=914;fiscal_year=2023
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2023 Regular Session House Bill 5019
  related:
  - appropriations-2023r1-hb5019
  - expenditures-914-fy2022
  - expenditures-914-fy2023
  supersedes: []
tags:
- oregon-budget
- join
- agency-914
- unreviewed
appropriation_document: appropriations-2023r1-hb5019
sibling_corpus: oregon-legislature
sibling_document_id: measure-2023r1-hb5019
agency_code: '914'
agency_registry_slug: oregon-housing-and-community-services-department
agency_registry_basis: das_number
agency_registry_basis_key: HOUSING & COMM SRVCS, DEPT OF
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Housing and Community Services Department
bill_recipient_count: 3
bill_recipients:
- name: Housing and Community Services Department
  sections:
  - '1'
  - '2'
  - '3'
  - '4'
  - '5'
  - '6'
  - '7'
  - '8'
  - '11'
  - '12'
  - '13'
  - '15'
  stated_amounts:
  - 7386826
  - 26213174
  - 200000
  - 20900000
  - 64300000
  - 5000000
  - 1125824
  - 1145303
  - 26135000
  - 1250000
  - 5000000
  - 200854
  shared_sections: []
  registry_match:
    matched_on: name
    registry_string: Housing and Community Services Department
    exact: true
biennium: ending 2023
fiscal_years:
- 2022
- 2023
biennium_to_fiscal_year_assumption: Oregon's fiscal year runs 1 July to 30 June and is named for the calendar
  year it ends in, so a biennium ending 30 June 2025 covers FY2024 and FY2025. This is a stated convention,
  not something the expenditure dataset asserts about itself.
---

> **NON-AUTHORITATIVE — UNREVIEWED.** This document links an appropriation to an
> agency's spending records. The spending figures **do not account for** the
> appropriation — see below. Neither side has been checked by a person.

# 2023 Regular Session House Bill 5019 → agency 914

## At a glance

2023 Regular Session House Bill 5019 appropriates to **Housing and Community Services Department**, the recipient as the bill words it, for the **biennium ending 2023**, which on the stated fiscal-year convention covers **FY2022–FY2023**.

The registry body this resolved to is **Housing and Community Services Department** (budget agency code `914`, registry slug `oregon-housing-and-community-services-department`). The registry's name for this body is "Housing and Community Services Department", the bill's wording.

The bill names 3 recipients in all: Housing and Community Services Department (sections 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 15); Oregon Department of Emergency Management (sections 9, 10); Department of Human Services (sections 16, 17, 18). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

In those fiscal years that agency recorded **$1,785,410,417.93** of spending across 1,849 transactions and 819 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2023r1-hb5019`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below.

- Sections 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 15 ("Housing and Community Services Department"): the bill states $7,386,826 and $26,213,174 and $200,000 and $20,900,000 and $64,300,000 and $5,000,000 and $1,125,824 and $1,145,303 and $26,135,000 and $1,250,000 and $5,000,000 and $200,854 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2022 | $939,452,566.34 |
| FY2023 | $845,957,851.59 |

## Provenance

- Appropriation figures: `appropriations-2023r1-hb5019` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2023r1-hb5019` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `oregon-housing-and-community-services-department` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 914`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `HOUSING & COMM SRVCS, DEPT OF`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
