---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2025r1-hb5016-agency-156
title: 2025 Regular Session House Bill 5016 → agency 156 spending, FY2026 only (partial biennium FY2026–FY2027)
doc_type: dataset_doc
citation: 'Join: 2025 Regular Session House Bill 5016 to Oregon Agency Expenditures agency 156'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB5016/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-156-fy2026
  dataset: expenditures
  key: agency=156;fiscal_year=2026
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2025 Regular Session House Bill 5016
  related:
  - appropriations-2025r1-hb5016
  - expenditures-156-fy2026
  supersedes: []
tags:
- oregon-budget
- join
- agency-156
- unreviewed
appropriation_document: appropriations-2025r1-hb5016
sibling_corpus: oregon-legislature
sibling_document_id: measure-2025r1-hb5016
agency_code: '156'
agency_registry_slug: legislative-administration-committee
agency_registry_basis: das_number
agency_registry_basis_key: LEGISLATIVE ADMIN CMTE
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Legislative Administration Committee
bill_recipient_count: 7
bill_recipients:
- name: Legislative Administration Committee
  sections:
  - '1'
  stated_amounts: []
  shared_sections: []
  biennium: beginning 2025
  biennium_fiscal_years:
  - 2026
  - 2027
  registry_match:
    matched_on: oar_name
    registry_string: Legislative Administration Committee
    exact: true
biennium: beginning 2025
fiscal_years:
- 2026
biennium_coverage: partial
biennium_fiscal_years:
- 2026
- 2027
fiscal_years_not_mirrored:
- 2027
biennium_to_fiscal_year_assumption: Oregon's fiscal year runs 1 July to 30 June and is named for the calendar
  year it ends in, so a biennium ending 30 June 2025 covers FY2024 and FY2025. This is a stated convention,
  not something the expenditure dataset asserts about itself.
---

> **NON-AUTHORITATIVE — UNREVIEWED.** This document links an appropriation to an
> agency's spending records. The spending figures **do not account for** the
> appropriation — see below. Neither side has been checked by a person.

> **PARTIAL BIENNIUM — FY2026 ONLY.** The appropriation is for the biennium FY2026–FY2027. The spending mirror holds FY2026 and holds nothing for FY2027, so every spending figure below covers part of the biennium. It is not a full-biennium total, and it must not be set against the appropriation as a share or a percentage spent.

# 2025 Regular Session House Bill 5016 → agency 156

## At a glance

2025 Regular Session House Bill 5016 appropriates to **Legislative Administration Committee**, the recipient as the bill words it, for the **biennium beginning 2025**, which on the stated fiscal-year convention covers **FY2026–FY2027**.

The registry body this resolved to is **Legislative Administration Committee** (budget agency code `156`, registry slug `legislative-administration-committee`). The bill's wording is the registry's OAR name for this body.

Read as "there is appropriated to <body>" sentences, the bill's sections name 7 recipients: Legislative Administration Committee (section 1); Legislative Assembly (sections 6, 7, 8); Legislative Counsel Committee (section 11); Legislative Fiscal Officer (section 14); Legislative Policy and Research Committee (section 15); Legislative Revenue Officer (section 16); Commission on Indian Services (section 17). Each one that resolves to a registry body has its own join document; those that do not are listed in `_meta/unresolved-agencies.md`.

**The spending mirror holds FY2026 only** — 1 of the biennium's 2 fiscal years. FY2027 is not in the mirror.

In FY2026 that agency recorded **$117,644,963.24** of spending across 420 transactions and 237 distinct payees. This is FY2026 alone, not the biennium.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2025r1-hb5016`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Section 1 ("Legislative Administration Committee"): the bill states no total amount for this recipient in the sections that name it (it may itemize; see `appropriations-2025r1-hb5016`).

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

**It also covers only part of the biennium.** The appropriation spans FY2026–FY2027; the spending shown is FY2026. Even setting aside that the agency's total is not the appropriation, the two do not cover the same period, so no ratio of one to the other is offered anywhere in this document and none should be derived from it.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2026 | $117,644,963.24 |

## Provenance

- Appropriation figures: `appropriations-2025r1-hb5016` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2025r1-hb5016` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `legislative-administration-committee` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 156`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `LEGISLATIVE ADMIN CMTE`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
