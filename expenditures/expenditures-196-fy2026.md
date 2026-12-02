---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: expenditures-196-fy2026
title: Dist Attorneys/Deputies — FY2026 expenditures
doc_type: dataset_doc
citation: Oregon Agency Expenditures, agency 196, FY2026
issuing_body: Oregon Department of Administrative Services
source_url: https://data.oregon.gov/d/y9g9-xsxs
source_format: soda
retrieved: '2026-12-02'
source_sha256: c9a376c396ff7f272cecfbe191e85da2125bb683d2e2625b65a3ee4cf84d46c9
snapshot_policy: hash-only
source_data_file: data/expenditures/expenditures-2026.parquet
status: current
content_mode: summary
last_verified: ''
verified_by: ''
maintainer: '@dzinck'
conversion_notes: Title is the source agency name title-cased for reading; the verbatim string is `agency_name`.
  Abbreviations are not expanded. Figures are aggregated, not extracted text.
relationships:
  implements: []
  implemented_by: []
  references_external: []
  related:
  - expenditures-196-fy2025
  - agency-expenditures
  supersedes: []
tags:
- oregon-budget
- expenditures
- fy2026
- agency-196
- dist-attorneys-deputies
agency_code: '196'
agency_registry_slug: district-attorneys-and-deputies
agency_registry_basis: das_number
agency_registry_basis_key: DIST ATTORNEYS/DEPUTIES
agency_registry_corpus: executive-regulatory-frameworks
agency_name: DIST ATTORNEYS/DEPUTIES
fiscal_year: 2026
total_expense: '1420093.88'
transaction_count: 12
---

> **NON-AUTHORITATIVE — AI-friendly reference only.** These are aggregates derived
> from a state dataset, not the official text of any budget or audit. Figures
> are as mirrored on 2026-12-02; the live dataset may have been revised since.
> Verify against the official source: `https://data.oregon.gov/d/y9g9-xsxs`

# Dist Attorneys/Deputies — FY2026 expenditures

## At a glance

Dist Attorneys/Deputies (agency code 196, recorded upstream as `DIST ATTORNEYS/DEPUTIES`) spent **$1,420,093.88** in fiscal year 2026, across 12 transaction records. That is down 13.5% from $1,641,970.27 in FY2025. The agency accounts for 0.00% of the $35,627,950,026.52 in statewide agency spending recorded for FY2026, ranking **61 of 80** agencies reporting that year.

The largest budget category was **budget class 4225** at $1,372,588.10 (96.7% of the agency's total).

## Spending by band

The leading digit of a budget class encodes its category. This grouping is a convention of Oregon's budget structure, not a line in the source data — see [the account code reference](../datasets/account-code-structure.md).

| Band | Amount | Share | Codes |
|---|---:|---:|---:|
| Services and supplies | $1,420,059.32 | 100.0% | 4 |
| Personnel services | $34.56 | 0.0% | 1 |

## Spending by budget class

| Code | Budget class | Band | Amount | Share | Records |
|---|---|---|---:|---:|---:|
The source data carries no label for 5 of the 5 budget classes below in FY2026: the `budget_class_1` field is absent from this agency's rows. The codes are as published; the band is derived from the code. No label has been filled in from another year.

| 4225 | (no label published) | Services and supplies | $1,372,588.10 | 96.7% | 5 |
| 4300 | (no label published) | Services and supplies | $41,369.68 | 2.9% | 4 |
| 4715 | (no label published) | Services and supplies | $6,020.93 | 0.4% | 1 |
| 4650 | (no label published) | Services and supplies | $80.61 | 0.0% | 1 |
| 3220 | (no label published) | Personnel services | $34.56 | 0.0% | 1 |

## Largest expenditure classes

The 5 largest of 5 expenditure classes used by this agency in FY2026.

| Code | Expenditure class | Amount | Share |
|---|---|---:|---:|
| 4600 | State Government Service Charges | $1,372,588.10 | 96.7% |
| 4500 | Professional Services Non-It | $41,369.68 | 2.9% |
| 4361 | Computer Technology Server Software<$10K | $6,020.93 | 0.4% |
| 4701 | Other Services | $80.61 | 0.0% |
| 3210 | Public Employees Retirement Contribution | $34.56 | 0.0% |

## Largest vendors

The 11 largest of 11 payees this agency recorded payments to in FY2026, accounting for 100.0% of its spending. Names are reproduced exactly as the state records them.

| Vendor | Amount | Share | Records |
|---|---:|---:|---:|
| DEPARTMENT OF ADMINISTRATIVE SERVICES | $1,354,345.71 | 95.4% | 2 |
| ESCRIBERS LLC | $22,857.60 | 1.6% | 1 |
| FREE STATE REPORTING INC | $12,547.90 | 0.9% | 1 |
| STATE OF OREGON SECRETARY OF STATE | $8,616.00 | 0.6% | 1 |
| STATE OF OREGON - SECRETARY OF STATE | $7,277.00 | 0.5% | 1 |
| US BANK CORPORATE PAYMENT SYSTEMS | $6,020.93 | 0.4% | 1 |
| TRANSPERFECT TRANSLATIONS INTERNATIONAL INC | $5,535.20 | 0.4% | 1 |
| OREGON DEPARTMENT OF EMERGENCY MANAGEMENT | $1,681.50 | 0.1% | 1 |
| OREGON GOVERNMENT ETHICS COMMISSION | $748.50 | 0.1% | 1 |
| VIQ SOLUTIONS INC | $428.98 | 0.0% | 1 |
| OREGON PUBLIC EMPLOYEES RETIREMENT SYSTEM | $34.56 | 0.0% | 1 |

## Curator notes

Figures are aggregated from 12 vendor-level transaction records covering 11 distinct payees. The vendor table above is the state's own published data, reproduced rather than summarised: a payee string is whatever was entered in the statewide financial system, so the same organisation can appear under several spellings and is not de-duplicated here. Treating each row as a distinct organisation will undercount the large ones.

Oregon budgets by **biennium**; this dataset reports by **fiscal year**. The two do not line up, and no mapping between them is applied here. Comparing these figures to a biennial appropriation requires stating that mapping explicitly — it is the single most likely source of a plausible wrong number.

## Verification

Every figure above is reproducible from the live API. The agency total:

```
https://data.oregon.gov/resource/y9g9-xsxs.json?$select=sum(expense)&$where=agency='196' AND fiscal_year='2026'
```

`src/build_documents.py --check` re-derives every number in this document from the committed Parquet mirror, and `src/ingest_expenditures.py --check` reconciles that mirror against the live API. Both run in CI. The recorded `source_sha256` is the hash of `expenditures-2026.parquet`, the file these figures were computed from.

