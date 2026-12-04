---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2021r1-hb5012-agency-198
title: 2021 Regular Session House Bill 5012 → agency 198 spending, FY2022–FY2023
doc_type: dataset_doc
citation: 'Join: 2021 Regular Session House Bill 5012 to Oregon Agency Expenditures agency 198'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/HB5012/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-198-fy2022
  dataset: expenditures
  key: agency=198;fiscal_year=2022
- document_id: expenditures-198-fy2023
  dataset: expenditures
  key: agency=198;fiscal_year=2023
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2021 Regular Session House Bill 5012
  related:
  - appropriations-2021r1-hb5012
  - expenditures-198-fy2022
  - expenditures-198-fy2023
  supersedes: []
tags:
- oregon-budget
- join
- agency-198
- unreviewed
appropriation_document: appropriations-2021r1-hb5012
sibling_corpus: oregon-legislature
sibling_document_id: measure-2021r1-hb5012
agency_code: '198'
agency_registry_slug: judicial-department
agency_registry_basis: das_number
agency_registry_basis_key: JUDICIAL DEPT
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Judicial Department
bill_recipient_count: 1
bill_recipients:
- name: Judicial Department
  sections:
  - '1'
  - '4'
  - '5'
  - '6'
  - '7'
  - '8'
  stated_amounts:
  - 334221
  - 53934
  - 7492047
  - 7492047
  - 12784050
  shared_sections: []
  biennium: beginning 2021
  biennium_fiscal_years:
  - 2022
  - 2023
  registry_match:
    matched_on: oar_name
    registry_string: Judicial Department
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

# 2021 Regular Session House Bill 5012 → agency 198

## At a glance

2021 Regular Session House Bill 5012 appropriates to **Judicial Department**, the recipient as the bill words it, for the **biennium beginning 2021**, which on the stated fiscal-year convention covers **FY2022–FY2023**.

The registry body this resolved to is **Judicial Department** (budget agency code `198`, registry slug `judicial-department`). The bill's wording is the registry's OAR name for this body.

The bill also has 2 sections that raise or lower an earlier appropriation or limitation ("is increased by", "is decreased by"). Those forms are not read, so this document says nothing about them: a body the bill names only that way has no join here, and one it names both ways has the amounts of the appropriation sections only (`_meta/unresolved-agencies.md`, section 5).

In those fiscal years that agency recorded **$209,256,656.27** of spending across 5,509 transactions and 1,696 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2021r1-hb5012`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Sections 1, 4, 5, 6, 7, 8 ("Judicial Department"): the bill states $334,221 and $53,934 and $7,492,047 and $7,492,047 and $12,784,050 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2022 | $112,466,574.45 |
| FY2023 | $96,790,081.82 |

## Provenance

- Appropriation figures: `appropriations-2021r1-hb5012` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2021r1-hb5012` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `judicial-department` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 198`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `JUDICIAL DEPT`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
