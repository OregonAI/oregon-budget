---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: join-2017r1-hb5032-agency-399
title: 2017 Regular Session House Bill 5032 → agency 399 spending, FY2019 only (partial biennium FY2018–FY2019)
doc_type: dataset_doc
citation: 'Join: 2017 Regular Session House Bill 5032 to Oregon Agency Expenditures agency 399'
issuing_body: Oregon Department of Administrative Services
source_url: https://olis.oregonlegislature.gov/liz/2017R1/Downloads/MeasureDocument/HB5032/Enrolled
source_format: soda
snapshot_policy: hash-only
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
human_reviewed: false
joins:
- document_id: expenditures-399-fy2019
  dataset: expenditures
  key: agency=399;fiscal_year=2019
relationships:
  implements: []
  implemented_by: []
  references_external:
  - 2017 Regular Session House Bill 5032
  related:
  - appropriations-2017r1-hb5032
  - expenditures-399-fy2019
  supersedes: []
tags:
- oregon-budget
- join
- agency-399
- unreviewed
appropriation_document: appropriations-2017r1-hb5032
sibling_corpus: oregon-legislature
sibling_document_id: measure-2017r1-hb5032
agency_code: '399'
agency_registry_slug: psychiatric-security-review-board
agency_registry_basis: das_number
agency_registry_basis_key: PSYCHIATRIC SECURITY REV BRD
agency_registry_corpus: executive-regulatory-frameworks
agency_registry_name: Psychiatric Security Review Board
bill_recipient_count: 1
bill_recipients:
- name: Psychiatric Security Review Board
  sections:
  - '1'
  stated_amounts:
  - 2999554
  shared_sections: []
  biennium: beginning 2017
  biennium_fiscal_years:
  - 2018
  - 2019
  registry_match:
    matched_on: oar_name
    registry_string: Psychiatric Security Review Board
    exact: true
biennium: beginning 2017
fiscal_years:
- 2019
biennium_coverage: partial
biennium_fiscal_years:
- 2018
- 2019
fiscal_years_not_mirrored:
- 2018
biennium_to_fiscal_year_assumption: Oregon's fiscal year runs 1 July to 30 June and is named for the calendar
  year it ends in, so a biennium ending 30 June 2025 covers FY2024 and FY2025. This is a stated convention,
  not something the expenditure dataset asserts about itself.
---

> **NON-AUTHORITATIVE — UNREVIEWED.** This document links an appropriation to an
> agency's spending records. The spending figures **do not account for** the
> appropriation — see below. Neither side has been checked by a person.

> **PARTIAL BIENNIUM — FY2019 ONLY.** The appropriation is for the biennium FY2018–FY2019. The spending mirror holds FY2019 and holds nothing for FY2018, so every spending figure below covers part of the biennium. It is not a full-biennium total, and it must not be set against the appropriation as a share or a percentage spent.

# 2017 Regular Session House Bill 5032 → agency 399

## At a glance

2017 Regular Session House Bill 5032 appropriates to **Psychiatric Security Review Board**, the recipient as the bill words it, for the **biennium beginning 2017**, which on the stated fiscal-year convention covers **FY2018–FY2019**.

The registry body this resolved to is **Psychiatric Security Review Board** (budget agency code `399`, registry slug `psychiatric-security-review-board`). The bill's wording is the registry's OAR name for this body.

**The spending mirror holds FY2019 only** — 1 of the biennium's 2 fiscal years. FY2018 is not in the mirror.

In FY2019 that agency recorded **$288,614.17** of spending across 52 transactions and 34 distinct payees. This is FY2019 alone, not the biennium.

## What the bill states for this recipient

Read out of the bill's sections by a parser (`appropriations-2017r1-hb5032`, not human-reviewed). These are appropriation figures, not spending, and they are not set against the spending below. Only sections that appropriate are read: a section that opens "... is amended to read" restates an earlier Act's appropriation, and an expenditure limitation ("the maximum limit for payment of expenses") appropriates nothing; neither is counted here.

- Section 1 ("Psychiatric Security Review Board"): the bill states $2,999,554 for this recipient alone.

## What this join does and does not say

**It links an entity and a period, not dollars.** The appropriation was made to this agency for a purpose stated in the bill. The figure above is that agency's *total* recorded spending from *every* funding source, at vendor-transaction grain. It is not the appropriation being spent, it is not a superset of it in any traceable way, and the two numbers must not be compared as though one accounts for the other.

**It also covers only part of the biennium.** The appropriation spans FY2018–FY2019; the spending shown is FY2019. Even setting aside that the agency's total is not the appropriation, the two do not cover the same period, so no ratio of one to the other is offered anywhere in this document and none should be derived from it.

Answering "was this appropriation spent?" needs an expenditure record carrying the appropriation's own identifier. This dataset has no such column, so that question cannot be answered from this corpus, and this document does not pretend otherwise.

## Agency spending by fiscal year

| Fiscal year | Recorded spending |
|---|---:|
| FY2019 | $288,614.17 |

## Provenance

- Appropriation figures: `appropriations-2017r1-hb5032` in this corpus — machine-extracted from bill text and **not human-reviewed**.
- Bill text: `measure-2017r1-hb5032` in the `oregon-legislature` corpus, referenced not copied.
- Agency identity: `psychiatric-security-review-board` in the `executive-regulatory-frameworks` corpus, whose registry carries the hand-reviewed `das_agency_number: 399`. Resolved here by matching the bill's own wording of the recipient against that registry, exact-only (see the match sentence under At a glance).
- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the expenditure feed's own name for this body, `PSYCHIATRIC SECURITY REV BRD`, to the same slug on basis `das_number`. The `agency_registry_basis` in this document's frontmatter is THAT claim, about THAT string — not a description of how the bill's wording matched.
- Spending: the committed Parquet mirror, reconciled against live SODA weekly.
