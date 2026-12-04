# Oregon Budget — Appropriations and Expenditures

> ## ⚠️ NON-AUTHORITATIVE — AI-friendly reference only
> Curated copies/summaries, not official text. Always verify at the
> authoritative source linked in each document. See [DISCLAIMER.md](DISCLAIMER.md).

Part of the OregonAI civic corpus platform
([reference architecture](https://github.com/OregonAI/corpus-toolkit)).
Archetype: **hybrid**. MCP interface: contract v1.

| Entry point | For |
|---|---|
| [llms.txt](llms.txt) | Machine-readable index — AI agents start here |
| [AGENTS.md](AGENTS.md) | Agent rules and anti-fabrication requirements |
| [STATUS.md](STATUS.md) | Generated health: freshness, coverage, drift |
| `_meta/corpus.yml` | Corpus configuration |

## What is here

Oregon state spending and budget data, as documents an AI agent can read and as a
queryable mirror.

| | |
|---|---|
| Agency-year documents | **624** — one per agency per fiscal year, FY2019–FY2026 |
| Dataset docs | 3 — the shape, keys, and quirks of each upstream Socrata dataset |
| Mirrored rows | **758,789**, totalling **$235,229,450,497.49** |
| Mirror format | Parquet, one file per fiscal year (5.9 MB total) |

624, not 656: 82 agencies × 8 years is an upper bound, but 32 of those agency-years have
no spending at all. Emitting documents for them would invent years that never happened.

### MCP tools

The five shared tools, plus `authority_chain`, plus two this corpus registers through
`plugins.tools_module` (corpus-toolkit ≥ 1.6.0):

| Tool | Returns |
|---|---|
| `list_datasets()` | the three live Socrata datasets, their filterable columns, and the known trap in each |
| `query_dataset(dataset, group_by?, …filters)` | a live aggregate, with the exact SoQL executed and an `executed_at` |
| `join_lookup(document_id \| dataset_key)` | the appropriation↔spending links for a document or a dataset key |

`query_dataset` builds its own SoQL from named, typed filters and does **not** accept a
`$where` string — a passthrough would let a caller reshape the query into something its
own `executed_query` no longer describes. Queries against budgeted revenue always carry
the `Totals` exclusion, whatever else was asked for.

### What the joins do and do not say

A join links an **entity and a period, never dollars to dollars.** An appropriation goes to
an agency for a stated purpose; the expenditure data records that agency's *total* spending
from *every* source. The two must not be compared as though one accounts for the other —
that is the "wrong join silently fabricates fiscal claims" failure this corpus was designed
against, and the easiest possible mistake to make with this data. Answering "was this
appropriation spent?" needs an expenditure record carrying the appropriation's identifier,
and this dataset has no such column.

**A join is built only for a bill that has an Enrolled document on file.** The legislature
mirror keeps only whether an Introduced and an Enrolled document of each measure are on
file; it drops every other version, so it cannot say how far a bill got. A bill with no
Enrolled document on file gets no join, because a join saying "HB 2408 appropriates to X"
beside the agency's real spending would state something the mirror gives no sign of
(oregon-budget#84). Its appropriation document stays in `bills/`, says **NO ENROLLED
DOCUMENT ON FILE** at the top, carries `enrolled: false` and the list of documents on file,
and does not say the bill appropriates anything. An Enrolled document means the bill passed
both chambers; the mirror does not record the Governor's action, so nothing here says a bill
was enacted or signed, and nothing says a bill without one died. `enrolled: false` is
recorded only for the sessions listed in `_meta/closed-sessions.yml` (the mirror of a
session still running has no Enrolled documents yet); a bill in any other session, or with
no document list at all, is `enrolled: null`, listed apart as *not known* (section 0b of
`_meta/unresolved-agencies.md`, with its reason), never as having no Enrolled document.
`_meta/unresolved-agencies.md` lists every bill with none on file by id (section 0).

**Coverage is deliberately small, and the denominator is the point:**

| | |
|---|---|
| appropriations extracted | **740** across 16 sessions (2017R1–2026R1) |
| of those, sums left blank in the bill text | 146 — the amount is blank in the mirrored text; every one is on a bill with no Enrolled document on file, so none is shown to have been appropriated |
| no Enrolled document on file in the mirror, session listed as closed → `enrolled: false`, no join, document kept | 469 |
| enrollment not known (no document list, or session not confirmed closed) | 0 |
| an Enrolled document is on file | 271 |
| of those, biennium entirely outside the mirrored years (FY2019–FY2026), or none recorded | 2 |
| of those, overlapping FY2019–FY2026, wholly or in part | 269 |
| bills with a recipient that resolves exactly → joined (**432 join documents**: one per registry body and biennium that the bill's "there is appropriated to <body>" sections name, 46 of these bills name several) | **267** |
| agency does not resolve → recorded unresolved, never guessed | 2 bills get no join: one names a body with no registry counterpart, one only restates earlier session laws. Across all bills 49 bill/recipient pairs name a body that does not resolve (29 the Emergency Board, 16 probable name variants awaiting a human, 2 bodies the registry has by name but with no `das_agency_number`, 1 with no counterpart, 1 restating-only), 47 of them on bills that are joined to their other recipients |

**What a join reads, and what it does not.** A join is built from sections that read "there is
appropriated to <body>, for the biennium ..., ... the amount of $N". Four kinds of section are
**not** read as an appropriation by the bill, and each is counted rather than hidden:

- *an expenditure limitation* ("the amount of $N is established for the biennium ... as the maximum
  limit for payment of expenses"): 680 figures in 205 bills. Shown on the bill's page apart, labelled,
  quoting each section's own clause (not a paraphrase of what the money is limited to); counted in no
  recipient's total;
- *a section that restates an earlier Act* ("Section 275, chapter 669, Oregon Laws 2021, is amended to
  read"): 15 sections in 7 Enrolled bills credit no recipient (`_meta/unresolved-agencies.md` section 6);
- *a section whose biennium is not stated* (a continuing appropriation, or a "period" such as "beginning on the
  effective date of this 2022 Act and ending January 1, 2023"): 2 recipient entries in 2 Enrolled bills,
  named in the join but credited with no amount (section 7);
- *an adjustment to an earlier appropriation* ("the General Fund appropriation made to X ... is increased by
  $N", "is decreased by $N"): **not read at all**, so a body whose money in a bill comes only that
  way has no join and no unresolved row: 2,763 sections in 37 Enrolled bills (section 5 lists
  the count per bill). No document here says a bill names every body it funds.

The biennium of a join is the one its recipient's own sections state, never the bill's first one: a
recipient named for two bienniums in a bill has one join per biennium (the second carries `-fyNNNN`
in its id), and no figure from one is printed under the other.

Four of the 469 bills with no Enrolled document also fall outside the mirrored years. Joins span **all
eight mirrored fiscal years** (FY2019–FY2026) across 58 agencies.

**147 of the 432 joins cover only part of their biennium, and say so.** The mirror's window
is read from `data/expenditures/manifest.json`, so a biennium the mirror holds one fiscal
year of is still joined to that year. That is 79 joins for the 2025–27 biennium, which has
FY2026 actuals and no FY2027 yet, and 68 for 2017–19, which has FY2019 and no FY2018. Each
such document opens with a **PARTIAL BIENNIUM** banner and carries `biennium_coverage: partial`,
`biennium_fiscal_years` and `fiscal_years_not_mirrored` in its frontmatter; the other 285
carry none of the three, and no partial join offers a spent-to-appropriated ratio. A tool
that sets an appropriation beside a join's spending must read `biennium_coverage` first,
or it compares a full biennium with half of one. `join_lookup` returns the field and a
warning. A fiscal year counts as held only when it is complete (its file was fetched at least 90
days after the year closed, or the manifest says so): if the dataset carries part of FY2027
before it closes, the 2025–27 joins stay partial and name FY2027 as in progress
(`fiscal_years_in_progress`) instead of reading as whole.

Mapping a biennium onto fiscal years is the single most likely source of a plausible wrong
number, so the assumption travels **on every join document** rather than living in a
script: Oregon's fiscal year runs 1 July–30 June and is named for the year it ends, so a
biennium ending 30 June 2025 covers FY2024–FY2025.

`join_lookup` answering `found: false` means *no join is recorded*, never *no relationship
exists*. For a bill with no Enrolled document on file the response says so (`enrolled: false`, the
documents on file, and the reason); `get_document` on an appropriation document returns the
same `enrolled` field in its `review_status` block, whether or not a person has reviewed it. 2 enrolled appropriations can never be joined at all (no fiscal
year of their biennium is mirrored, or none is recorded), and 2 more bills get no join because no recipient they name resolves
(one names a body with no registry counterpart, one only restates earlier session laws).

### Two provenance clocks, never one

This is a **hybrid** corpus, and its two halves are dated differently. The mirrored data
carries a git commit and a `retrieved:` date; anything read live from the API carries an
`executed_at` timestamp and the exact query that produced it. An answer that draws on both
must show both. Presenting one as-of date for the pair is how a stale number acquires a
fresh-looking citation.

## Rebuilding

```
pip install -r requirements.txt -r requirements-build.txt
python3 src/ingest_expenditures.py      # mirror SODA -> data/expenditures/*.parquet
python3 src/build_documents.py          # 624 agency-year documents
python3 src/build_dataset_docs.py       # 3 dataset docs
python3 src/extract_appropriations.py --sibling ../oregon-legislature --session 2025R1
python3 src/build_joins.py              # 432 joins, one per (enrolled appropriation, recipient body, biennium); prunes the rest
python3 src/build_graph.py              # _meta/graph.json
```

`requirements.txt` is what the **server** needs; `requirements-build.txt` adds pyarrow and
duckdb, which only the rebuild uses. The Docker image installs the first and not the
second — the MCP server never reads the Parquet, so shipping ~60 MB of wheels no request
touches would be waste.

Every one of those has a `--check` that verifies rather than regenerates, and each is
wired into CI. The split is deliberate:

| Check | Runs | Why there |
|---|---|---|
| `build_documents.py --check` | every PR | offline; re-derives every agency-year document's figures from the Parquet |
| `build_graph.py --check` | every PR | offline; catches a document added without rebuilding the graph |
| `ingest_expenditures.py --check` | weekly | needs the live API; compares row count **and** summed expense per year |
| `build_dataset_docs.py --check` | weekly | needs the live API; detects upstream schema drift |
| `build_joins.py --check` | every PR | offline; every `document_id` resolves, every key selects rows, every join rests on a bill with `enrolled: true`, and every join over part of its biennium (2025–27: FY2026 only; 2017–19: FY2019 only) is marked partial (fields, title and PARTIAL BIENNIUM banner), re-derived from the bill and the manifest |
| `extract_appropriations.py --check` | every PR | clones the sibling; all 6,123 quoted bill lines must still exist, and every document's `enrolled` must agree with the sibling's document list and `_meta/closed-sessions.yml`, and every listed session's recorded dates must match the sibling |
| `link_agency_registry.py --check` | every PR | offline; every agency name string is a recorded decision, and every stamped slug agrees with the crosswalk |
| `link_agency_registry.py --verify-registry` | locally, in review | resolves every crosswalk slug and DAS number against ERF; **exits 2**, never 0, with no sibling present |

The live checks are deliberately not per-PR. A gate that depends on a third party being up
goes red for reasons unrelated to the change, and a gate that cries wolf is one people
learn to ignore.

`build_documents.py --check` exists because `corpus-verify-provenance` structurally cannot
check these documents: they are derived aggregates, not extracted source text, so it
reports "0 full-text sections verified" — honestly, and usefully, but it is not a content
check. Recording a hash and calling that verified would be a check that passes because it
is not running.

## Known traps in the source data

Measured, not assumed. The full detail is in `datasets/*.md`.

- **`mwsa-rpk9` contains its own `Totals` row.** Summing all 80 rows reports
  $281,553,047,958 against a true $140,776,523,979 — exactly double Oregon's 2025–27
  budget, with no error to signal it. Filter `dept_no = 'Totals'` before any aggregate.
- **Socrata returns 1000 rows by default and emits no continuation token.** A single
  request looks complete and is not; `$limit=60000` against a 101,178-row year returns
  exactly 60,000. Every paged fetch here reconciles against a separate `count(*)`.
- **Three datasets, three agency identifier systems, and the names never match.** Zero
  exact string matches between the 84 agency names in expenditures and the 79 in budgeted
  revenue. Join on `dept_no / 100`, never on a name.
- **Budgets are biennial; expenditures are by fiscal year.** No mapping between them is
  applied anywhere in this repo. Stating it per join is required, and it is the single
  most likely source of a plausible wrong number.

## A note on vendors

The source names 98,933 distinct payees, and the documents report the largest per
agency-year alongside budget and expenditure classes. This is public record published by
the State of Oregon under `USGOV_WORKS`, and who the state pays is the substance of the
transparency question rather than an incidental detail of it. Nothing is masked or
withheld.

One caveat that is a data-quality point, not a privacy one: a payee string is whatever was
entered in the statewide financial system, so the same organisation can appear under
several spellings and is **not** de-duplicated here. Treating each distinct string as a
distinct organisation will undercount the large ones.

## License
Content (curated government material): CC0-1.0. Tooling, structure,
metadata: MIT. See [LICENSE](LICENSE).
