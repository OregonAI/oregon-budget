---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: expenditures-172-fy2026
title: Facilites Auth, Oregon — FY2026 expenditures
doc_type: dataset_doc
citation: Oregon Agency Expenditures, agency 172, FY2026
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
  - expenditures-172-fy2025
  - agency-expenditures
  supersedes: []
tags:
- oregon-budget
- expenditures
- fy2026
- agency-172
- facilites-auth-oregon
agency_code: '172'
agency_registry_slug: oregon-facilities-authority
agency_registry_basis: das_number
agency_registry_basis_key: FACILITES AUTH, OREGON
agency_registry_corpus: executive-regulatory-frameworks
agency_name: FACILITES AUTH, OREGON
fiscal_year: 2026
total_expense: '250749.87'
transaction_count: 8
---

> **NON-AUTHORITATIVE — AI-friendly reference only.** These are aggregates derived
> from a state dataset, not the official text of any budget or audit. Figures
> are as mirrored on 2026-12-02; the live dataset may have been revised since.
> Verify against the official source: `https://data.oregon.gov/d/y9g9-xsxs`

# Facilites Auth, Oregon — FY2026 expenditures

## At a glance

Facilites Auth, Oregon (agency code 172, recorded upstream as `FACILITES AUTH, OREGON`) spent **$250,749.87** in fiscal year 2026, across 8 transaction records. That is up 19.7% from $209,463.71 in FY2025. The agency accounts for 0.00% of the $35,627,950,026.52 in statewide agency spending recorded for FY2026, ranking **72 of 80** agencies reporting that year.

The largest budget category was **budget class 4300** at $237,620.20 (94.8% of the agency's total).

## Spending by band

The leading digit of a budget class encodes its category. This grouping is a convention of Oregon's budget structure, not a line in the source data — see [the account code reference](../datasets/account-code-structure.md).

| Band | Amount | Share | Codes |
|---|---:|---:|---:|
| Services and supplies | $250,749.87 | 100.0% | 5 |

## Spending by budget class

| Code | Budget class | Band | Amount | Share | Records |
|---|---|---|---:|---:|---:|
The source data carries no label for 5 of the 5 budget classes below in FY2026: the `budget_class_1` field is absent from this agency's rows. The codes are as published; the band is derived from the code. No label has been filled in from another year.

| 4300 | (no label published) | Services and supplies | $237,620.20 | 94.8% | 2 |
| 4325 | (no label published) | Services and supplies | $8,879.20 | 3.5% | 2 |
| 4400 | (no label published) | Services and supplies | $3,250.00 | 1.3% | 1 |
| 4225 | (no label published) | Services and supplies | $983.77 | 0.4% | 2 |
| 4650 | (no label published) | Services and supplies | $16.70 | 0.0% | 1 |

## Largest expenditure classes

The 5 largest of 5 expenditure classes used by this agency in FY2026.

| Code | Expenditure class | Amount | Share |
|---|---|---:|---:|
| 4500 | Professional Services Non-It | $237,620.20 | 94.8% |
| 4550 | Attorney General Legal Fees | $8,879.20 | 3.5% |
| 4250 | Dues/Memberships | $3,250.00 | 1.3% |
| 4600 | State Government Service Charges | $983.77 | 0.4% |
| 4701 | Other Services | $16.70 | 0.0% |

## Largest vendors

The 3 largest of 3 payees this agency recorded payments to in FY2026, accounting for 100.0% of its spending. Names are reproduced exactly as the state records them.

| Vendor | Amount | Share | Records |
|---|---:|---:|---:|
| TONKON TORP LLP | $200,321.47 | 79.9% | 5 |
| OREGON STATE TREASURY | $48,202.00 | 19.2% | 2 |
| STATE OF OREGON DEPARTMENT OF JUSTICE | $2,226.40 | 0.9% | 1 |

## Curator notes

Figures are aggregated from 8 vendor-level transaction records covering 3 distinct payees. The vendor table above is the state's own published data, reproduced rather than summarised: a payee string is whatever was entered in the statewide financial system, so the same organisation can appear under several spellings and is not de-duplicated here. Treating each row as a distinct organisation will undercount the large ones.

Oregon budgets by **biennium**; this dataset reports by **fiscal year**. The two do not line up, and no mapping between them is applied here. Comparing these figures to a biennial appropriation requires stating that mapping explicitly — it is the single most likely source of a plausible wrong number.

## Verification

Every figure above is reproducible from the live API. The agency total:

```
https://data.oregon.gov/resource/y9g9-xsxs.json?$select=sum(expense)&$where=agency='172' AND fiscal_year='2026'
```

`src/build_documents.py --check` re-derives every number in this document from the committed Parquet mirror, and `src/ingest_expenditures.py --check` reconciles that mirror against the live API. Both run in CI. The recorded `source_sha256` is the hash of `expenditures-2026.parquet`, the file these figures were computed from.

