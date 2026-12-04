---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2019r1-sb5506-agency-213
title: 2019 Regular Session Senate Bill 5506 → agency 213 spending, FY2020–FY2021
doc_type: dataset_doc
citation: 'Join: 2019 Regular Session Senate Bill 5506 to Oregon Agency Expenditures agency 213'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2019R1/Downloads/MeasureDocument/SB5506/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-213-fy2020
  dataset: expenditures
  key: agency=213;fiscal_year=2020
- document_id: expenditures-213-fy2021
  dataset: expenditures
  key: agency=213;fiscal_year=2021
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2019 Regular Session Senate Bill 5506
  related:
  - appropriations-2019r1-sb5506
  - expenditures-213-fy2020
  - expenditures-213-fy2021
  supersedes: []
tags:
- oregon-budget
- join
- agency-213
- unreviewed
appropriation_document: appropriations-2019r1-sb5506
sibling_corpus: oregon-legislature
sibling_document_id: measure-2019r1-sb5506
agency_code: '213'
agency_registry_slug: oregon-criminal-justice-commission
agency_registry_basis: das_number
agency_registry_basis_key: CRIMINAL JUSTICE CMSN
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Oregon Criminal Justice Commission
bill_recipient_count: 1
bill_recipients:
- name: Oregon Criminal Justice Commission
  sections:
  - '1'
  stated_amounts:
  - 68022397
  shared_sections: []
  biennium: beginning 2019
  biennium_fiscal_years:
  - 2020
  - 2021
  registry_match:
    matched_on: oar_name
    registry_string: Oregon Criminal Justice Commission
    exact: true
biennium: beginning 2019
fiscal_years:
- 2020
- 2021
biennium_to_fiscal_year_assumption: Oregon's fiscal year runs 1 July to 30 June and is named for the calendar
  year it ends in, so a biennium ending 30 June 2025 covers FY2024 and FY2025. This is a stated convention,
  not something the expenditure dataset asserts about itself.
---

> **NON-AUTHORITATIVE — UNREVIEWED.** This document links an appropriation to an
> agency's spending records. The spending figures **do not account for** the
> appropriation — see below. Neither side has been checked by a person.

# 2019 Regular Session Senate Bill 5506 → agency 213

## At a glance

2019 Regular Session Senate Bill 5506 appropriates to **Oregon Criminal Justice Commission**, the recipient as the bill words it, for the **biennium beginning 2019**, which on the stated fiscal-year convention covers **FY2020–FY2021**.

The registry body this resolved to is **Oregon Criminal Justice Commission** (budget agency code `213`, registry slug `oregon-criminal-justice-commission`). The bill's wording is the registry's OAR name for this body.

In those fiscal years that agency recorded **$81,750,667.14** of spending across 306 transactions and 140 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2019r1-sb5506`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Section 1 ("Oregon Criminal Justice Commission"): the bill states $68,022,397 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2020 | $34,294,651.28 |
| FY2021 | $47,456,015.86 |

## Provenance

- Appropriation figures: `appropriations-2019r1-sb5506` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2019r1-sb5506` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `oregon-criminal-justice-commission` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 213`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `CRIMINAL JUSTICE CMSN`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
