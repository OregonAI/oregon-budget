---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2025r1-sb5550-agency-914
title: 2025 Regular Session Senate Bill 5550 → agency 914 spending, FY2024–FY2025
doc_type: dataset_doc
citation: 'Join: 2025 Regular Session Senate Bill 5550 to Oregon Agency Expenditures agency 914'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/SB5550/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-914-fy2024
  dataset: expenditures
  key: agency=914;fiscal_year=2024
- document_id: expenditures-914-fy2025
  dataset: expenditures
  key: agency=914;fiscal_year=2025
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2025 Regular Session Senate Bill 5550
  related:
  - appropriations-2025r1-sb5550
  - expenditures-914-fy2024
  - expenditures-914-fy2025
  supersedes: []
tags:
- oregon-budget
- join
- agency-914
- unreviewed
appropriation_document: appropriations-2025r1-sb5550
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-sb5550
agency_code: '914'
agency_registry_slug: oregon-housing-and-community-services-department
agency_registry_basis: das_number
agency_registry_basis_key: HOUSING & COMM SRVCS, DEPT OF
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Housing and Community Services Department
bill_recipient_count: 4
bill_recipients:
- name: Housing and Community Services Department
  sections:
  - '197'
  - '198'
  stated_amounts:
  - 3200000
  - 14757
  shared_sections: []
  biennium: ending 2025
  biennium_fiscal_years:
  - 2024
  - 2025
  registry_match:
    matched_on: name
    registry_string: Housing and Community Services Department
    exact: true
biennium: ending 2025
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

# 2025 Regular Session Senate Bill 5550 → agency 914

## At a glance

2025 Regular Session Senate Bill 5550 appropriates to **Housing and Community Services Department**, the recipient as the bill words it, for the **biennium ending 2025**, which on the stated fiscal-year convention covers **FY2024–FY2025**.

The registry body this resolved to is **Housing and Community Services Department** (budget agency code `914`, registry slug `oregon-housing-and-community-services-department`). The registry's name for this body is "Housing and Community Services Department", the bill's wording.

Read as "there is appropriated to <body>" sentences, the bill's sections name 4 recipients: Oregon Business Development Department (sections 109, 110); State Forestry Department (section 116); Housing and Community Services Department (sections 197, 198); Legislative Policy and Research Office (section 203). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

The bill also has 194 sections that raise or lower an earlier appropriation or limitation ("is increased by", "is decreased by"). Those forms are not read, so this document says nothing about them: a body the bill names only that way has no join here, and one it names both ways has the amounts of the appropriation sections only (`_meta/unresolved-agencies.md`, section 5).

In those fiscal years that agency recorded **$1,892,317,477.32** of spending across 2,828 transactions and 1,190 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2025r1-sb5550`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Sections 197, 198 ("Housing and Community Services Department"): the bill states $3,200,000 and $14,757 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2024 | $827,623,730.20 |
| FY2025 | $1,064,693,747.12 |

## Provenance

- Appropriation figures: `appropriations-2025r1-sb5550` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2025r1-sb5550` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `oregon-housing-and-community-services-department` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 914`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `HOUSING & COMM SRVCS, DEPT OF`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
