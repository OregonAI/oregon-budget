---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: expenditures-104-fy2026
title: Public Records Advocate, Office of — FY2026 expenditures
doc_type: dataset_doc
citation: Oregon Agency Expenditures, agency 104, FY2026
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
  - expenditures-104-fy2025
  - agency-expenditures
  supersedes: []
tags:
- oregon-budget
- expenditures
- fy2026
- agency-104
- public-records-advocate-office-of
agency_code: '104'
agency_registry_slug: public-records-advocate
agency_registry_basis: das_number
agency_registry_basis_key: PUBLIC RECORDS ADVOCATE, OFFICE OF
agency_registry_corpus: executive-regulatory-frameworks
agency_name: PUBLIC RECORDS ADVOCATE, OFFICE OF
fiscal_year: 2026
total_expense: '49776.20'
transaction_count: 15
---

> **NON-AUTHORITATIVE — AI-friendly reference only.** These are aggregates derived
> from a state dataset, not the official text of any budget or audit. Figures
> are as mirrored on 2026-12-02; the live dataset may have been revised since.
> Verify against the official source: `https://data.oregon.gov/d/y9g9-xsxs`

# Public Records Advocate, Office of — FY2026 expenditures

## At a glance

Public Records Advocate, Office of (agency code 104, recorded upstream as `PUBLIC RECORDS ADVOCATE, OFFICE OF`) spent **$49,776.20** in fiscal year 2026, across 15 transaction records. That is up 0.4% from $49,580.73 in FY2025. The agency accounts for 0.00% of the $35,627,950,026.52 in statewide agency spending recorded for FY2026, ranking **79 of 80** agencies reporting that year.

The largest budget category was **budget class 4650** at $29,344.01 (59.0% of the agency's total).

## Spending by band

The leading digit of a budget class encodes its category. This grouping is a convention of Oregon's budget structure, not a line in the source data — see [the account code reference](../datasets/account-code-structure.md).

| Band | Amount | Share | Codes |
|---|---:|---:|---:|
| Services and supplies | $49,758.51 | 100.0% | 6 |
| Personnel services | $17.69 | 0.0% | 1 |

## Spending by budget class

| Code | Budget class | Band | Amount | Share | Records |
|---|---|---|---:|---:|---:|
The source data carries no label for 7 of the 7 budget classes below in FY2026: the `budget_class_1` field is absent from this agency's rows. The codes are as published; the band is derived from the code. No label has been filled in from another year.

| 4650 | (no label published) | Services and supplies | $29,344.01 | 59.0% | 2 |
| 4225 | (no label published) | Services and supplies | $15,536.02 | 31.2% | 6 |
| 4250 | (no label published) | Services and supplies | $3,971.44 | 8.0% | 2 |
| 4100 | (no label published) | Services and supplies | $522.20 | 1.0% | 2 |
| 4200 | (no label published) | Services and supplies | $307.89 | 0.6% | 1 |
| 4715 | (no label published) | Services and supplies | $76.95 | 0.2% | 1 |
| 3270 | (no label published) | Personnel services | $17.69 | 0.0% | 1 |

## Largest expenditure classes

The 9 largest of 9 expenditure classes used by this agency in FY2026.

| Code | Expenditure class | Amount | Share |
|---|---|---:|---:|
| 4701 | Other Services | $29,344.01 | 59.0% |
| 4600 | State Government Service Charges | $15,536.02 | 31.2% |
| 4367 | Computer Technology Pc Support | $3,754.00 | 7.5% |
| 4109 | Instate Mileage Reimbursement-Full Rate | $403.20 | 0.8% |
| 4301 | Telecom/Voice Usage | $307.89 | 0.6% |
| 4375 | Computer Technology Computer Processing | $217.44 | 0.4% |
| 4101 | Instate Meals With Overnight Stay | $119.00 | 0.2% |
| 4366 | Computer Technology Pc Software<$10K | $76.95 | 0.2% |
| 3263 | Medical,Dental,Life Insurance | $17.69 | 0.0% |

## Largest vendors

The 9 largest of 9 payees this agency recorded payments to in FY2026, accounting for 100.0% of its spending. Names are reproduced exactly as the state records them.

| Vendor | Amount | Share | Records |
|---|---:|---:|---:|
| DEPARTMENT OF ADMINISTRATIVE SERVICES | $48,665.91 | 97.8% | 6 |
| TODD M ALBERT | $522.20 | 1.0% | 2 |
| SECRETARY OF STATE | $151.76 | 0.3% | 1 |
| OREGON STATE TREASURY | $133.50 | 0.3% | 1 |
| OREGON DEPARTMENT OF EMERGENCY MANAGEMENT | $93.50 | 0.2% | 1 |
| SHI INTERNATIONAL CORP | $76.95 | 0.2% | 1 |
| STATE OF OREGON SECRETARY OF STATE | $75.88 | 0.2% | 1 |
| OREGON GOVERNMENT ETHICS COMMISSION | $41.50 | 0.1% | 1 |
| OREGON PUBLIC EMPLOYEES RETIREMENT SYSTEM | $15.00 | 0.0% | 1 |

## Curator notes

Figures are aggregated from 15 vendor-level transaction records covering 9 distinct payees. The vendor table above is the state's own published data, reproduced rather than summarised: a payee string is whatever was entered in the statewide financial system, so the same organisation can appear under several spellings and is not de-duplicated here. Treating each row as a distinct organisation will undercount the large ones.

Oregon budgets by **biennium**; this dataset reports by **fiscal year**. The two do not line up, and no mapping between them is applied here. Comparing these figures to a biennial appropriation requires stating that mapping explicitly — it is the single most likely source of a plausible wrong number.

## Verification

Every figure above is reproducible from the live API. The agency total:

```
https://data.oregon.gov/resource/y9g9-xsxs.json?$select=sum(expense)&$where=agency='104' AND fiscal_year='2026'
```

`src/build_documents.py --check` re-derives every number in this document from the committed Parquet mirror, and `src/ingest_expenditures.py --check` reconciles that mirror against the live API. Both run in CI. The recorded `source_sha256` is the hash of `expenditures-2026.parquet`, the file these figures were computed from.

