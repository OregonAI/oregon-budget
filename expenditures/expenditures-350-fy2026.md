---
schema_version: 1
corpus: oregon-budget
jurisdiction: oregon
id: expenditures-350-fy2026
title: Columbia River Gorge Cmsn — FY2026 expenditures
doc_type: dataset_doc
citation: Oregon Agency Expenditures, agency 350, FY2026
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
  - expenditures-350-fy2025
  - agency-expenditures
  supersedes: []
tags:
- oregon-budget
- expenditures
- fy2026
- agency-350
- columbia-river-gorge-cmsn
agency_code: '350'
agency_registry_slug: columbia-river-gorge-commission
agency_registry_basis: das_number
agency_registry_basis_key: COLUMBIA RIVER GORGE CMSN
agency_registry_corpus: executive-regulatory-frameworks
agency_name: COLUMBIA RIVER GORGE CMSN
fiscal_year: 2026
total_expense: '931483.29'
transaction_count: 16
---

> **NON-AUTHORITATIVE — AI-friendly reference only.** These are aggregates derived
> from a state dataset, not the official text of any budget or audit. Figures
> are as mirrored on 2026-12-02; the live dataset may have been revised since.
> Verify against the official source: `https://data.oregon.gov/d/y9g9-xsxs`

# Columbia River Gorge Cmsn — FY2026 expenditures

## At a glance

Columbia River Gorge Cmsn (agency code 350, recorded upstream as `COLUMBIA RIVER GORGE CMSN`) spent **$931,483.29** in fiscal year 2026, across 16 transaction records. That is down 15.4% from $1,100,669.06 in FY2025. The agency accounts for 0.00% of the $35,627,950,026.52 in statewide agency spending recorded for FY2026, ranking **65 of 80** agencies reporting that year.

The largest budget category was **budget class 4300** at $904,592.66 (97.1% of the agency's total).

## Spending by band

The leading digit of a budget class encodes its category. This grouping is a convention of Oregon's budget structure, not a line in the source data — see [the account code reference](../datasets/account-code-structure.md).

| Band | Amount | Share | Codes |
|---|---:|---:|---:|
| Services and supplies | $931,483.29 | 100.0% | 9 |

## Spending by budget class

| Code | Budget class | Band | Amount | Share | Records |
|---|---|---|---:|---:|---:|
The source data carries no label for 9 of the 9 budget classes below in FY2026: the `budget_class_1` field is absent from this agency's rows. The codes are as published; the band is derived from the code. No label has been filled in from another year.

| 4300 | (no label published) | Services and supplies | $904,592.66 | 97.1% | 1 |
| 4225 | (no label published) | Services and supplies | $23,940.06 | 2.6% | 2 |
| 4100 | (no label published) | Services and supplies | $857.29 | 0.1% | 6 |
| 4650 | (no label published) | Services and supplies | $732.96 | 0.1% | 2 |
| 4250 | (no label published) | Services and supplies | $552.17 | 0.1% | 1 |
| 4425 | (no label published) | Services and supplies | $328.49 | 0.0% | 1 |
| 4575 | (no label published) | Services and supplies | $305.70 | 0.0% | 1 |
| 4125 | (no label published) | Services and supplies | $111.55 | 0.0% | 1 |
| 4175 | (no label published) | Services and supplies | $62.41 | 0.0% | 1 |

## Largest expenditure classes

The 12 largest of 12 expenditure classes used by this agency in FY2026.

| Code | Expenditure class | Amount | Share |
|---|---|---:|---:|
| 4500 | Professional Services Non-It | $904,592.66 | 97.1% |
| 4600 | State Government Service Charges | $23,940.06 | 2.6% |
| 4111 | Instate Mileage Reimbursmnt-Volunteers | $689.29 | 0.1% |
| 4255 | Prizes And Awards | $670.55 | 0.1% |
| 4375 | Computer Technology Computer Processing | $552.17 | 0.1% |
| 4800 | Interagency Lease Payments | $328.49 | 0.0% |
| 4977 | Agency Program Related Reimbursements | $305.70 | 0.0% |
| 4101 | Instate Meals With Overnight Stay | $154.00 | 0.0% |
| 4150 | Out-Of-State Lodging | $111.55 | 0.0% |
| 4201 | Office Services | $62.41 | 0.0% |
| 4704 | Other Supplies | $62.41 | 0.0% |
| 4104 | Instate Travel Miscellaneous Expenses | $14.00 | 0.0% |

## Largest vendors

The 7 largest of 7 payees this agency recorded payments to in FY2026, accounting for 100.0% of its spending. Names are reproduced exactly as the state records them.

| Vendor | Amount | Share | Records |
|---|---:|---:|---:|
| COLUMBIA RIVER GORGE COMMISSION | $905,813.72 | 97.2% | 2 |
| DEPARTMENT OF ADMINISTRATIVE SERVICES | $22,719.00 | 2.4% | 1 |
| US BANK CORPORATE PAYMENT SYSTEMS | $1,968.46 | 0.2% | 5 |
| CARINA MILLER | $670.41 | 0.1% | 3 |
| RODGER NICHOLS | $127.38 | 0.0% | 2 |
| PRINT IT INC | $124.82 | 0.0% | 2 |
| ROBERT LIBERTY | $59.50 | 0.0% | 1 |

## Curator notes

Figures are aggregated from 16 vendor-level transaction records covering 7 distinct payees. The vendor table above is the state's own published data, reproduced rather than summarised: a payee string is whatever was entered in the statewide financial system, so the same organisation can appear under several spellings and is not de-duplicated here. Treating each row as a distinct organisation will undercount the large ones.

Oregon budgets by **biennium**; this dataset reports by **fiscal year**. The two do not line up, and no mapping between them is applied here. Comparing these figures to a biennial appropriation requires stating that mapping explicitly — it is the single most likely source of a plausible wrong number.

## Verification

Every figure above is reproducible from the live API. The agency total:

```
https://data.oregon.gov/resource/y9g9-xsxs.json?$select=sum(expense)&$where=agency='350' AND fiscal_year='2026'
```

`src/build_documents.py --check` re-derives every number in this document from the committed Parquet mirror, and `src/ingest_expenditures.py --check` reconciles that mirror against the live API. Both run in CI. The recorded `source_sha256` is the hash of `expenditures-2026.parquet`, the file these figures were computed from.

