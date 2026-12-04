---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2021r1-hb5024-agency-443
title: 2021 Regular Session House Bill 5024 → agency 443 spending, FY2022–FY2023
doc_type: dataset_doc
citation: 'Join: 2021 Regular Session House Bill 5024 to Oregon Agency Expenditures agency 443'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2021R1/Downloads/MeasureDocument/HB5024/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-443-fy2022
  dataset: expenditures
  key: agency=443;fiscal_year=2022
- document_id: expenditures-443-fy2023
  dataset: expenditures
  key: agency=443;fiscal_year=2023
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2021 Regular Session House Bill 5024
  related:
  - appropriations-2021r1-hb5024
  - expenditures-443-fy2022
  - expenditures-443-fy2023
  supersedes: []
tags:
- oregon-budget
- join
- agency-443
- unreviewed
appropriation_document: appropriations-2021r1-hb5024
sibling_corpus: oregon-legislature
sibling_document_id: measure-2021r1-hb5024
agency_code: '443'
agency_registry_slug: oregon-health-authority
agency_registry_basis: exact
agency_registry_basis_key: OREGON HEALTH AUTHORITY
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Oregon Health Authority
bill_recipient_count: 2
bill_recipients:
- name: Oregon Health Authority
  sections:
  - '1'
  stated_amounts: []
  shared_sections: []
  biennium: beginning 2021
  biennium_fiscal_years:
  - 2022
  - 2023
  registry_match:
    matched_on: oar_name
    registry_string: Oregon Health Authority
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

# 2021 Regular Session House Bill 5024 → agency 443

## At a glance

2021 Regular Session House Bill 5024 appropriates to **Oregon Health Authority**, the recipient as the bill words it, for the **biennium beginning 2021**, which on the stated fiscal-year convention covers **FY2022–FY2023**.

The registry body this resolved to is **Oregon Health Authority** (budget agency code `443`, registry slug `oregon-health-authority`). The bill's wording is the registry's OAR name for this body.

Read as "there is appropriated to <body>" sentences, the bill's sections name 2 recipients: Oregon Health Authority (section 1); Emergency Board (sections 10, 11). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

In those fiscal years that agency recorded **$8,656,898,812.07** of spending across 12,811 transactions and 4,451 distinct payees.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2021r1-hb5024`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Section 1 ("Oregon Health Authority"): the bill states no total amount for this recipient in the sections that name it (it may itemize; see `appropriations-2021r1-hb5024`).

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2022 | $4,337,364,011.26 |
| FY2023 | $4,319,534,800.81 |

## Provenance

- Appropriation figures: `appropriations-2021r1-hb5024` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2021r1-hb5024` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `oregon-health-authority` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 443`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `OREGON HEALTH AUTHORITY`, to the same slug on basis `exact`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
