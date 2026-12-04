---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2024r1-sb5701-agency-107
title: 2024 Regular Session Senate Bill 5701 → agency 107 spending, FY2024–FY2025
doc_type: dataset_doc
citation: 'Join: 2024 Regular Session Senate Bill 5701 to Oregon Agency Expenditures agency 107'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2024R1/Downloads/MeasureDocument/SB5701/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-107-fy2024
  dataset: expenditures
  key: agency=107;fiscal_year=2024
- document_id: expenditures-107-fy2025
  dataset: expenditures
  key: agency=107;fiscal_year=2025
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2024 Regular Session Senate Bill 5701
  related:
  - appropriations-2024r1-sb5701
  - expenditures-107-fy2024
  - expenditures-107-fy2025
  supersedes: []
tags:
- oregon-budget
- join
- agency-107
- unreviewed
appropriation_document: appropriations-2024r1-sb5701
sibling_corpus: oregon-legislature
sibling_document_id: measure-2024r1-sb5701
agency_code: '107'
agency_registry_slug: department-of-administrative-services
agency_registry_basis: das_number
agency_registry_basis_key: ADMINISTRATIVE SRVCS, DEPT OF
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Oregon Department of Administrative Services
bill_recipient_count: 15
bill_recipients:
- name: Oregon Department of Administrative Services
  sections:
  - '316'
  - '423'
  - '424'
  - '425'
  - '426'
  - '427'
  - '479'
  - '498'
  - '499'
  stated_amounts:
  - 1000000
  - 100000
  - 2500000
  - 375000
  - 1250000
  - 1000000
  - 1000000
  - 2000000
  shared_sections: []
  biennium: ending 2025
  biennium_fiscal_years:
  - 2024
  - 2025
  registry_match:
    matched_on: name
    registry_string: Oregon Department of Administrative Services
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

# 2024 Regular Session Senate Bill 5701 → agency 107

## At a glance

2024 Regular Session Senate Bill 5701 appropriates to **Oregon Department of Administrative Services**, the recipient as the bill words it, for the **biennium ending 2025**, which on the stated fiscal-year convention covers **FY2024–FY2025**.

The registry body this resolved to is **Oregon Department of Administrative Services** (budget agency code `107`, registry slug `department-of-administrative-services`). The registry's name for this body is "Oregon Department of Administrative Services", the bill's wording.

Read as "there is appropriated to <body>" sentences, the bill's sections name 15 recipients: Department of Justice (section 22); Public Defense Services Commission (sections 27, 28, 343); Housing and Community Services Department (section 36); State Forestry Department (section 154); Higher Education Coordinating Commission (sections 311, 312, 487, 507); Oregon Department of Administrative Services (sections 316, 423, 424, 425, 426, 427, 479, 498, 499); Emergency Board (sections 325, 413, 500, 501); Department of the State Fire Marshal (section 331); Department of State Lands (section 358); Department of Transportation (sections 361, 362, 503, 509); State Department of Agriculture (section 408); Water Resources Department (sections 409, 502); Oregon Health Authority (section 422); Oregon Watershed Enhancement Board (section 457); Oregon Business Development Department (sections 492, 495, 496, 497). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

The bill also has 447 sections that raise or lower an earlier appropriation or limitation ("is increased by", "is decreased by"). Those forms are not read, so this document says nothing about them: a body the bill names only that way has no join here, and one it names both ways has the amounts of the appropriation sections only (`_meta/unresolved-agencies.md`, section 5).

In those fiscal years that agency recorded **$1,816,598,168.17** of spending across 4,333 transactions and 2,002 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2024r1-sb5701`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Sections 316, 423, 424, 425, 426, 427, 479, 498, 499 ("Oregon Department of Administrative Services"): the bill states $1,000,000 and $100,000 and $2,500,000 and $375,000 and $1,250,000 and $1,000,000 and $1,000,000 and $2,000,000 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2024 | $904,990,522.63 |
| FY2025 | $911,607,645.54 |

## Provenance

- Appropriation figures: `appropriations-2024r1-sb5701` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2024r1-sb5701` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `department-of-administrative-services` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 107`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `ADMINISTRATIVE SRVCS, DEPT OF`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
