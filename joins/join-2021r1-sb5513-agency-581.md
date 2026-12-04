---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2021r1-sb5513-agency-581
title: 2021 Regular Session Senate Bill 5513 → agency 581 spending, FY2022–FY2023
doc_type: dataset_doc
citation: 'Join: 2021 Regular Session Senate Bill 5513 to Oregon Agency Expenditures agency 581'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/SB5513/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-581-fy2022
  dataset: expenditures
  key: agency=581;fiscal_year=2022
- document_id: expenditures-581-fy2023
  dataset: expenditures
  key: agency=581;fiscal_year=2023
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2021 Regular Session Senate Bill 5513
  related:
  - appropriations-2021r1-sb5513
  - expenditures-581-fy2022
  - expenditures-581-fy2023
  supersedes: []
tags:
- oregon-budget
- join
- agency-581
- unreviewed
appropriation_document: appropriations-2021r1-sb5513
sibling_corpus: oregon-legislature
sibling_document_id: measure-2021r1-sb5513
agency_code: '581'
agency_registry_slug: oregon-department-of-education
agency_registry_basis: das_number
agency_registry_basis_key: EDUCATION, DEPT OF
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Department of Education
bill_recipient_count: 1
bill_recipients:
- name: Department of Education
  sections:
  - '1'
  - '2'
  - '3'
  - '4'
  stated_amounts:
  - 174618343
  - 48238961
  shared_sections: []
  biennium: beginning 2021
  biennium_fiscal_years:
  - 2022
  - 2023
  registry_match:
    matched_on: name
    registry_string: Department of Education
    exact: true
biennium: beginning 2021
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

# 2021 Regular Session Senate Bill 5513 → agency 581

## At a glance

2021 Regular Session Senate Bill 5513 appropriates to **Department of Education**, the recipient as the bill words it, for the **biennium beginning 2021**, which on the stated fiscal-year convention covers **FY2022–FY2023**.

The registry body this resolved to is **Department of Education** (budget agency code `581`, registry slug `oregon-department-of-education`). The registry's name for this body is "Department of Education", the bill's wording.

In those fiscal years that agency recorded **$24,046,343,779.24** of spending across 6,379 transactions and 2,917 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2021r1-sb5513`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Sections 1, 2, 3, 4 ("Department of Education"): the bill states $174,618,343 and $48,238,961 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2022 | $11,666,797,730.47 |
| FY2023 | $12,379,546,048.77 |

## Provenance

- Appropriation figures: `appropriations-2021r1-sb5513` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2021r1-sb5513` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `oregon-department-of-education` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 581`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `EDUCATION, DEPT OF`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
