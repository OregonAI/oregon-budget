---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2023r1-hb3410-agency-603
title: 2023 Regular Session House Bill 3410 → agency 603 spending, FY2024–FY2025
doc_type: dataset_doc
citation: 'Join: 2023 Regular Session House Bill 3410 to Oregon Agency Expenditures agency 603'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/HB3410/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-603-fy2024
  dataset: expenditures
  key: agency=603;fiscal_year=2024
- document_id: expenditures-603-fy2025
  dataset: expenditures
  key: agency=603;fiscal_year=2025
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2023 Regular Session House Bill 3410
  related:
  - appropriations-2023r1-hb3410
  - expenditures-603-fy2024
  - expenditures-603-fy2025
  supersedes: []
tags:
- oregon-budget
- join
- agency-603
- unreviewed
appropriation_document: appropriations-2023r1-hb3410
sibling_corpus: oregon-legislature
sibling_document_id: measure-2023r1-hb3410
agency_code: '603'
agency_registry_slug: department-of-agriculture
agency_registry_basis: das_number
agency_registry_basis_key: AGRICULTURE, DEPT OF
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: State Department of Agriculture
bill_recipient_count: 3
bill_recipients:
- name: State Department of Agriculture
  sections:
  - '14'
  stated_amounts:
  - 9000000
  shared_sections: []
  biennium: beginning 2023
  biennium_fiscal_years:
  - 2024
  - 2025
  registry_match:
    matched_on: name
    registry_string: State Department of Agriculture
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

# 2023 Regular Session House Bill 3410 → agency 603

## At a glance

2023 Regular Session House Bill 3410 appropriates to **State Department of Agriculture**, the recipient as the bill words it, for the **biennium beginning 2023**, which on the stated fiscal-year convention covers **FY2024–FY2025**.

The registry body this resolved to is **State Department of Agriculture** (budget agency code `603`, registry slug `department-of-agriculture`). The registry's name for this body is "State Department of Agriculture", the bill's wording.

Read as "there is appropriated to <body>" sentences, the bill's sections name 3 recipients: Higher Education Coordinating Commission (sections 1, 18); Oregon Department of Administrative Services (sections 8, 12); State Department of Agriculture (section 14). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

In those fiscal years that agency recorded **$63,590,406.88** of spending across 3,205 transactions and 1,124 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2023r1-hb3410`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Section 14 ("State Department of Agriculture"): the bill states $9,000,000 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2024 | $27,746,339.71 |
| FY2025 | $35,844,067.17 |

## Provenance

- Appropriation figures: `appropriations-2023r1-hb3410` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2023r1-hb3410` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `department-of-agriculture` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 603`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `AGRICULTURE, DEPT OF`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
