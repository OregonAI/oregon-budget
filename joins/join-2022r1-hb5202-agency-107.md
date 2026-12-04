---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2022r1-hb5202-agency-107
title: 2022 Regular Session House Bill 5202 → agency 107 spending, FY2022–FY2023
doc_type: dataset_doc
citation: 'Join: 2022 Regular Session House Bill 5202 to Oregon Agency Expenditures agency 107'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2022R1/Downloads/MeasureDocument/HB5202/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-107-fy2022
  dataset: expenditures
  key: agency=107;fiscal_year=2022
- document_id: expenditures-107-fy2023
  dataset: expenditures
  key: agency=107;fiscal_year=2023
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2022 Regular Session House Bill 5202
  related:
  - appropriations-2022r1-hb5202
  - expenditures-107-fy2022
  - expenditures-107-fy2023
  supersedes: []
tags:
- oregon-budget
- join
- agency-107
- unreviewed
appropriation_document: appropriations-2022r1-hb5202
sibling_corpus: oregon-legislature
sibling_document_id: measure-2022r1-hb5202
agency_code: '107'
agency_registry_slug: department-of-administrative-services
agency_registry_basis: das_number
agency_registry_basis_key: ADMINISTRATIVE SRVCS, DEPT OF
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Oregon Department of Administrative Services
bill_recipient_count: 25
bill_recipients:
- name: Oregon Department of Administrative Services
  sections:
  - '221'
  - '223'
  - '323'
  - '324'
  - '325'
  - '334'
  - '343'
  - '344'
  - '345'
  - '346'
  - '379'
  - '380'
  - '381'
  - '382'
  - '383'
  - '384'
  - '423'
  - '425'
  - '445'
  - '446'
  - '451'
  stated_amounts:
  - 4000000
  - 3345000
  - 120000000
  - 65000000
  - 500000
  - 1000000
  - 22000000
  - 7897000
  - 1200000
  - 8228100
  - 100000
  - 85661
  - 69722
  - 2534000
  - 375000
  - 10000000
  - 10000000
  shared_sections: []
  biennium: ending 2023
  biennium_fiscal_years:
  - 2022
  - 2023
  registry_match:
    matched_on: name
    registry_string: Oregon Department of Administrative Services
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

# 2022 Regular Session House Bill 5202 → agency 107

## At a glance

2022 Regular Session House Bill 5202 appropriates to **Oregon Department of Administrative Services**, the recipient as the bill words it, for the **biennium ending 2023**, which on the stated fiscal-year convention covers **FY2022–FY2023**.

The registry body this resolved to is **Oregon Department of Administrative Services** (budget agency code `107`, registry slug `department-of-administrative-services`). The registry's name for this body is "Oregon Department of Administrative Services", the bill's wording.

Read as "there is appropriated to <body>" sentences, the bill's sections name 25 recipients: Public Defense Services Commission (sections 28, 122, 188); Judicial Department (sections 79, 293, 294, 336); Oregon Business Development Department (sections 82, 296, 297, 298, 299, 321, 415, 418); Oregon Board of Licensed Professional Counselors and Therapists (section 92); Oregon Board of Psychology (section 93); Department of Justice (sections 105, 216, 225, 226, 320); State Department of Energy (sections 135, 393); Water Resources Department (section 140); Department of Transportation (sections 144, 342, 404); Emergency Board (sections 148, 312, 385, 447, 455); Public Employees Retirement System (section 193); Oregon Department of Administrative Services (sections 221, 223, 323, 324, 325, 334, 343, 344, 345, 346, 379, 380, 381, 382, 383, 384, 423, 425, 445, 446, 451); Oregon Department of Emergency Management (sections 233, 236, 241, 390); Housing and Community Services Department (sections 246, 248, 250, 352, 353, 354, 355, 356, 357, 392); State Department of Agriculture (section 253); Department of State Lands (section 286); Department of State Police (section 291); Oregon Watershed Enhancement Board (sections 302, 303, 304, 306); Department of Education (sections 358, 359, 360); Oregon Health Authority (sections 364, 368); Department of Environmental Quality (sections 395, 397); State Department of Fish and Wildlife (section 401); Higher Education Coordinating Commission (section 412); Department of Revenue (section 449); Oregon Department of Aviation (sections 456, 457, 458). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

The bill also has 331 sections that raise or lower an earlier appropriation or limitation ("is increased by", "is decreased by"). Those forms are not read, so this document says nothing about them: a body the bill names only that way has no join here, and one it names both ways has the amounts of the appropriation sections only (`_meta/unresolved-agencies.md`, section 5).

In those fiscal years that agency recorded **$4,981,678,029.94** of spending across 4,779 transactions and 2,281 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2022r1-hb5202`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Sections 221, 223, 323, 324, 325, 334, 343, 344, 345, 346, 379, 380, 381, 382, 383, 384, 423, 425, 445, 446, 451 ("Oregon Department of Administrative Services"): the bill states $4,000,000 and $3,345,000 and $120,000,000 and $65,000,000 and $500,000 and $1,000,000 and $22,000,000 and $7,897,000 and $1,200,000 and $8,228,100 and $100,000 and $85,661 and $69,722 and $2,534,000 and $375,000 and $10,000,000 and $10,000,000 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2022 | $3,501,528,244.90 |
| FY2023 | $1,480,149,785.04 |

## Provenance

- Appropriation figures: `appropriations-2022r1-hb5202` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2022r1-hb5202` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `department-of-administrative-services` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 107`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `ADMINISTRATIVE SRVCS, DEPT OF`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
