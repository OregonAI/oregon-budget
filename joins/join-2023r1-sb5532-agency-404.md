---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2023r1-sb5532-agency-404
title: 2023 Regular Session Senate Bill 5532 → agency 404 spending, FY2024–FY2025
doc_type: dataset_doc
citation: 'Join: 2023 Regular Session Senate Bill 5532 to Oregon Agency Expenditures agency 404'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2023R1/Downloads/MeasureDocument/SB5532/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-404-fy2024
  dataset: expenditures
  key: agency=404;fiscal_year=2024
- document_id: expenditures-404-fy2025
  dataset: expenditures
  key: agency=404;fiscal_year=2025
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2023 Regular Session Senate Bill 5532
  related:
  - appropriations-2023r1-sb5532
  - expenditures-404-fy2024
  - expenditures-404-fy2025
  supersedes: []
tags:
- oregon-budget
- join
- agency-404
- unreviewed
appropriation_document: appropriations-2023r1-sb5532
sibling_corpus: oregon-legislature
sibling_document_id: measure-2023r1-sb5532
agency_code: '404'
agency_registry_slug: office-of-public-defense-services
agency_registry_basis: das_number
agency_registry_basis_key: PUBLIC DEFENSE SERVICES
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Office of Public Defense Services
bill_recipient_count: 2
bill_recipients:
- name: Public Defense Services Commission
  sections:
  - '1'
  stated_amounts: []
  shared_sections: []
  biennium: beginning 2023
  biennium_fiscal_years:
  - 2024
  - 2025
  registry_match:
    matched_on: alias
    registry_string: Public Defense Services Commission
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

# 2023 Regular Session Senate Bill 5532 → agency 404

## At a glance

2023 Regular Session Senate Bill 5532 appropriates to **Public Defense Services Commission**, the recipient as the bill words it, for the **biennium beginning 2023**, which on the stated fiscal-year convention covers **FY2024–FY2025**.

The registry body this resolved to is **Office of Public Defense Services** (budget agency code `404`, registry slug `office-of-public-defense-services`). The registry lists "Public Defense Services Commission" as an alias of this body.

Read as "there is appropriated to <body>" sentences, the bill's sections name 2 recipients: Public Defense Services Commission (section 1); Emergency Board (section 3). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

The bill also has 2 sections that raise or lower an earlier appropriation or limitation ("is increased by", "is decreased by"). Those forms are not read, so this document says nothing about them: a body the bill names only that way has no join here, and one it names both ways has the amounts of the appropriation sections only (`_meta/unresolved-agencies.md`, section 5).

In those fiscal years that agency recorded **$500,142,594.94** of spending across 3,971 transactions and 1,228 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2023r1-sb5532`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Section 1 ("Public Defense Services Commission"): the bill states no total amount for this recipient in the sections that name it (it may itemize; see `appropriations-2023r1-sb5532`).

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2024 | $234,822,311.92 |
| FY2025 | $265,320,283.02 |

## Provenance

- Appropriation figures: `appropriations-2023r1-sb5532` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2023r1-sb5532` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `office-of-public-defense-services` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 404`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `PUBLIC DEFENSE SERVICES`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
