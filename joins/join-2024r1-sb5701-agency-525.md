---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2024r1-sb5701-agency-525
title: 2024 Regular Session Senate Bill 5701 → agency 525 spending, FY2024–FY2025
doc_type: dataset_doc
citation: 'Join: 2024 Regular Session Senate Bill 5701 to Oregon Agency Expenditures agency 525'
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
- document_id: expenditures-525-fy2024
  dataset: expenditures
  key: agency=525;fiscal_year=2024
- document_id: expenditures-525-fy2025
  dataset: expenditures
  key: agency=525;fiscal_year=2025
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2024 Regular Session Senate Bill 5701
  related:
  - appropriations-2024r1-sb5701
  - expenditures-525-fy2024
  - expenditures-525-fy2025
  supersedes: []
tags:
- oregon-budget
- join
- agency-525
- unreviewed
appropriation_document: appropriations-2024r1-sb5701
sibling_corpus: oregon-legislature
sibling_document_id: measure-2024r1-sb5701
agency_code: '525'
agency_registry_slug: higher-education-coordinating-commission
agency_registry_basis: das_number
agency_registry_basis_key: HI-ED COORD CMSN
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Higher Education Coordinating Commission
bill_recipient_count: 15
bill_recipients:
- name: Higher Education Coordinating Commission
  sections:
  - '311'
  - '312'
  - '487'
  - '507'
  stated_amounts:
  - 126000
  - 180000
  - 10000000
  shared_sections: []
  biennium: ending 2025
  biennium_fiscal_years:
  - 2024
  - 2025
  registry_match:
    matched_on: oar_name
    registry_string: Higher Education Coordinating Commission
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

# 2024 Regular Session Senate Bill 5701 → agency 525

## At a glance

2024 Regular Session Senate Bill 5701 appropriates to **Higher Education Coordinating Commission**, the recipient as the bill words it, for the **biennium ending 2025**, which on the stated fiscal-year convention covers **FY2024–FY2025**.

The registry body this resolved to is **Higher Education Coordinating Commission** (budget agency code `525`, registry slug `higher-education-coordinating-commission`). The bill's wording is the registry's OAR name for this body.

Read as "there is appropriated to <body>" sentences, the bill's sections name 15 recipients: Department of Justice (section 22); Public Defense Services Commission (sections 27, 28, 343); Housing and Community Services Department (section 36); State Forestry Department (section 154); Higher Education Coordinating Commission (sections 311, 312, 487, 507); Oregon Department of Administrative Services (sections 316, 423, 424, 425, 426, 427, 479, 498, 499); Emergency Board (sections 325, 413, 500, 501); Department of the State Fire Marshal (section 331); Department of State Lands (section 358); Department of Transportation (sections 361, 362, 503, 509); State Department of Agriculture (section 408); Water Resources Department (sections 409, 502); Oregon Health Authority (section 422); Oregon Watershed Enhancement Board (section 457); Oregon Business Development Department (sections 492, 495, 496, 497). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

The bill also has 447 sections that raise or lower an earlier appropriation or limitation ("is increased by", "is decreased by"). Those forms are not read, so this document says nothing about them: a body the bill names only that way has no join here, and one it names both ways has the amounts of the appropriation sections only (`_meta/unresolved-agencies.md`, section 5).

In those fiscal years that agency recorded **$4,030,586,234.15** of spending across 1,924 transactions and 735 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2024r1-sb5701`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Sections 311, 312, 487, 507 ("Higher Education Coordinating Commission"): the bill states $126,000 and $180,000 and $10,000,000 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2024 | $2,090,241,581.73 |
| FY2025 | $1,940,344,652.42 |

## Provenance

- Appropriation figures: `appropriations-2024r1-sb5701` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2024r1-sb5701` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `higher-education-coordinating-commission` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 525`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `HI-ED COORD CMSN`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
