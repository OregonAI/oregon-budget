# Changelog — Oregon Budget — Appropriations and Expenditures

Keep a Changelog format; ISO dates. Change types: Added, Source-Updated,
Superseded, Repealed, Removed, Verified, Fixed, Security.
Repo-curation dates only — official effective dates live in frontmatter.

## [Unreleased]

### Added
- 2026-12-13 -- **The `Dockerfile` builds the semantic (vector) index in the image build** (#99, corpus-toolkit#256).
  Stage 1 fetches the pinned static CPU model `minishlab/potion-retrieval-32M` (`corpus-fetch-semantic-model`,
  checked against the new `_meta/semantic-model.manifest.json`) and builds the index from the documents the image
  holds (`corpus-build-semantic-index`); the serving image copies only `/embeddings`, sets `CORPUS_EMBEDDINGS_DIR`
  and `CORPUS_SEMANTIC_DIR`, and fails the build if the index and the corpus disagree on document count. It holds
  no model and no `model2vec`, so queries need `CORPUS_SEMANTIC_ENCODER_URL` (the shared static encoder) at run
  time. `_meta/corpus.yml` names `semantic_backend`, `semantic_model` and `semantic_model_revision` under
  `plugins:`. Stage 1's toolkit install is derived from `requirements.txt`, still the only pin site.
  `tests/test_image.py` pins all of it. The GPU-built index mounted from the host is no longer how the corpus
  is served. No document, snapshot or source file changed.

### Fixed
- 2026-12-03 — **Second review of #85-#87 (findings 1-6, 9).** (1) A section that amends "Section N,
  chapter ___, Oregon Laws YYYY (Enrolled ... Bill N), is amended to read" (a same-session Act not
  yet chaptered) is now an amending section too: 2024R1 SB 5701 section 501 ($4,700,000 to the
  Emergency Board, restating section 40 of 2024R1 HB 5204) no longer counts as a recipient section
  of SB 5701. Forms of "is amended to read" opening a section over all 271 Enrolled bills: 38 "chapter
  N", 2 "chapter ___", 2 "as amended by ... chapter N", 2 "ORS N" (statute text, 2019R1 HB 2006, no
  figure and no body, not read). 15 sections in 7 bills in all; no other section changed class.
  Joins: none added or deleted, no amount, year or key changed; the 14 SB 5701 joins lose "501" from
  the Emergency Board's section list. (3) Bill pages with several recipients (65 pages) no longer say
  "This bill names N recipients": they say N recipients "are named in the appropriation sections this
  page reads" and that adjustment sections are not read, with their count for that bill (SB 5701:
  15 read, 447 sections not read). (4) `_meta/line-items.json`: each row's `biennium` is the one its
  own section states; null with `biennium_reason` where the section states none. Of 1,827 rows,
  207 changed: 185 rows of amending sections (they carry the earlier Act's biennium, or one where
  the bill's own was null) and 22 rows of appropriation sections that state none (now null).
  The bill documents carry `section_bienniums`. (5) The limitation label is "Expenditure limitation
  — not an appropriation" and quotes each section's own clause (e.g. "is established for the
  biennium beginning July 1, 2017, as the maximum limit for payment of administrative expenses by
  the Bureau of Labor and Industries") instead of the paraphrase "from other revenue", which was
  wrong for limits on federal funds and lottery moneys; the line-items export's reason for a
  limitation section says the same. (6) New tests pin the per-figure biennium, the amending-head
  anchor, the `--check` recipient comparison, the out-of-range skip, the digest rule, the adjustment
  count, the two-word name floor and the recipient count; each was checked by applying the matching
  mutation. (9) `--verify-registry` also fails when a coded row's alias equals, or differs by
  "Oregon"/"State" from, the name of a row with no `das_agency_number` (and the reverse), and when a
  coded alias or `oar_name` is made only of kind-of-body words ("Board", "The Commission"); it
  passes on the pinned registry (ERF 6f139e5). Wording: the `erf_agencies` docstring and the 2017R1
  SB 5508 test docstring no longer misdescribe what they cover; the pin-bump entry no longer says
  the registry "resolves the current names".
- 2026-12-03 — **Review of #85-#87: a join states only what the section says (blockers B1-B3).**
  Measured against the legislature mirror, bill by bill. (B1) An expenditure limitation ("the
  amount of $N is established ... as the maximum limit for payment of expenses") is not an
  appropriation: 680 such figures in 205 bills are no longer in any recipient's total and the
  bill page shows them apart, labelled, in the bill's words. (B2) The biennium comes from the
  section that states the amount, not the bill's first: `join-2023r1-hb5019-agency-100` is
  now FY2024-FY2025 and 6 joins that printed another biennium's amounts are corrected; a
  recipient named for a second biennium in one bill gets a second join whose id ends `-fyNNNN`
  (6 such). (B3) A section that "is amended to read" an earlier Act's section credits no one:
  15 sections in 7 Enrolled bills (14 at first; the second review found 2024R1 SB 5701 section
  501, which cites "chapter ___" for a same-session Act, see the second-review entry below).
  **One join that is on main was removed:** `join-2018r1-hb5201-agency-524` (2018R1 HB 5201 to
  agency 524, the Chief Education Office; on main as "FY2019 only") rested only on section 48,
  which opens "Section 1, chapter 594, Oregon Laws 2017, ... is amended to read" and so restates
  a 2017 appropriation; under B3 it credits no recipient. Whether an amending section that
  RAISES an amount ("[ $4,022,118] $8,616,069") is a new appropriation of the difference is the
  owner's decision and is not made here. Six other joins that earlier commits of this branch
  built were deleted before they ever reached main: `hb5006-agency-914` (2025), `hb5202-agency-581`
  (2022; its sections state a period, not a biennium), `sb5550-107`, `sb5550-525`, `hb5045-107` and
  `hb5045-581` (the last four rested only on amending sections; for the owner to confirm).
  Result, re-measured: **432 joins, 715 entries, 267 bills; against the 260 joins on main, 173
  added, 1 deleted (`join-2018r1-hb5201-agency-524`), 259 modified, 0 unchanged** (the figures
  of the first #85 pass, 433/717/+172/0 deleted, are superseded by this). Scripts confirm per bill that
  recipient totals never exceed the bill's own appropriation sections and that every printed
  amount is an appropriation clause of the join's biennium.
- S5 coverage wording: adjustments to earlier appropriations ("is increased by", "is decreased by")
  are NOT read. 2,763 such sections in 37 Enrolled bills are counted per bill in
  `_meta/unresolved-agencies.md` section 5; README, llms.txt and AGENTS.md say so. A parser is a follow-up.
- S6: `_meta/line-items.json` rows now carry the recipient of their own section (`appropriated_to`,
  null with `appropriated_to_reason` where the section names none or several, or is an
  amending/limitation/adjustment section); added `section`, `section_recipients`, `section_kind`.
- S7: the Board of Psychology and the LPCT board are in the registry by exact name with no
  `das_agency_number`; the report lists them in section 3 and the crosswalk says so.
- S8: `link_agency_registry.py --verify-registry` fails when a registry `name` equals or normalises
  to another row's name/alias or is a single generic word (minimum 2 words, justified from the
  registry: 3 real coded bodies have 2); CI runs it on the pin.
- The 90-day completeness margin (`YEAR_CLOSE_MARGIN_DAYS`) is a chosen margin, not a derived one.
- `_meta/corpus.yml` counts re-measured (1,800 documents).

- 2026-12-03 — **A bill that appropriates to several bodies is joined to each of them (#85).**
  Re-measured against the current tree: of the 271 bills with an Enrolled document, 46 name
  more than one recipient in separate "there is appropriated to the X" sentences (the issue
  counted 56 joins before #84 retired 388); 40 had a join for the first only and 6 (the
  Emergency-Board-first omnibus bills, e.g. 2017R1 HB 5006 with ten further bodies) had none.
  `extract_appropriations.py` now records every recipient with the sections that name it
  and the stated totals of the sections that name only it (`appropriation_recipients`,
  regenerated for all 740 bill documents); each section of a multi-section bill says which
  recipient it is for, and the summary no longer puts the whole bill under the first
  (`appropriated_to` is unchanged and still the first). `build_joins.py` builds one join per
  registry body: **433 join documents (717 entries) from 261 (260 on main plus HB 5031 from the pin
  bump): +172 new, 0 deleted** at the time of this entry. The review entry above corrected that
  to the final **432 joins, 715 entries: 173 added and 1 deleted against main**
  (`join-2018r1-hb5201-agency-524`, which is on main and rested only on an amending section). 267 of the 269
  in-range enrolled bills have a join; 2 have none (an Elliott State Research Forest
  Authority bill, a modifies-only bill). A section that names two recipients attributes its
  amount to neither and the join says so; a recipient with no stated total says the bill
  states none. A recipient that does not resolve is listed in the unresolved report (49
  bill/recipient pairs, 47 on bills that were joined to their other recipients; 29 are the
  Emergency Board). Two new names (Oregon Board of Licensed Professional Counselors and
  Therapists, Oregon Board of Psychology) are recorded in `_meta/agency-crosswalk.yml` as
  `not-reviewed`; the crosswalk's bill domain now counts every named recipient. Itemized
  "(1) To the X:" bills are not split (none has an Enrolled document today).
  - A covered fiscal year in which the agency recorded no spending (agency 258 has no FY2022
    row, and 2022R1 HB 5202 is a 258 join) no longer gets a `joins:` key pointing at an
    agency-year document that does not exist (#87, smaller item); the join says the mirror
    holds no spending for it.
  - `join_lookup` returns `bill_recipients`, `bill_recipient_count` and `agency_registry_name`.
- 2026-12-03 — **A join names the recipient as the bill words it, and the registry body
  separately (#86).** The sentence was "appropriates to **<registry name>**", which in 6 of the
  260 joins on main (the issue's 13 included joins #84 retired) named a body the bill does not (bill: Department of Early Learning and Care, Department
  of the State Fire Marshal, Oregon Department of Emergency Management; registry: the Education
  Department's Early Learning Division, State Police's Office of State Fire Marshal, the Military
  Department's Office of Emergency Management). It now prints the bill's own words, then "The
  registry body this resolved to is ...", then why: the registry's OAR name, an alias it lists,
  its own name for the body, or a difference of only a leading "Oregon"/"State". Nothing says a
  body was renamed or is "now" something: no mirrored source in this corpus says so. New
  frontmatter: `agency_registry_name`, `bill_recipients[].registry_match`.

- 2026-12-03 — **A part-year fiscal year in the mirror cannot make a biennium read as whole
  (#87).** `mirrored_years` now counts only COMPLETE years: a year whose file was fetched
  at least 90 days after it closed (`YEAR_CLOSE_MARGIN_DAYS`, a judgement, not a measured fact),
  or one the manifest marks `complete`. A year with no fetch date and no flag is not assumed
  complete. Today FY2019-FY2026 are all complete (FY2026 was fetched 155 days after it closed),
  so no join changes; had the dataset carried FY2027 rows on a refresh before June 2027 plus the
  margin, the 79 2025-27 joins would have lost the PARTIAL BIENNIUM banner. Now they keep it,
  the part-year rows are not counted, and `fiscal_years_in_progress: [2027]` and the banner name
  the year. Smaller items from the same issue: a missing or malformed manifest exits with a
  message naming the file (it raised a raw `FileNotFoundError`/`KeyError` at import); a gap in
  the manifest reads "FY2019–FY2022, FY2024–FY2026" instead of one continuous span; the
  coverage fields are typed by `--check` (`extra_schema_checks` cannot do it: it parses the
  whole `.md` as YAML and frontmatter is not a YAML document); the `joins:` key for a year with
  no rows is gone (see #85 above); `join_lookup` on an enrolled bill that can never be joined
  (2017R1 SB 5508) is now tested; stale counts in `_meta/source-manifest.yml`,
  `_meta/corpus.yml` and `ci.yml` re-measured (758,789 rows, FY2019-FY2026, 624 agency-year
  documents, 6,096 quoted lines). The ingest does not write `complete` yet.

### Changed
- 2026-12-03 — **ERF registry pin bumped 34930fcd → 6f139e5d, joins regenerated (#86).** The
  registry's entries for DAS 588, 260, 258 and 404 changed (executive-regulatory-
  frameworks#466); a join prints the bill's wording and the registry's name side by side and
  does not say either is the current one, since no mirrored source records a rename. Against the 260 joins on main: **1 added** (`join-2025r1-hb5031-agency-404`,
  HB 5031 "Oregon Public Defense Commission"; the issue expected two, but the other bill,
  SB 1165, has no Enrolled document on file and so gets no join), **70 modified, name only**
  (the `appropriates to **...**` name is the registry's `name`, which ERF changed to the
  statutory name for 18 coded bodies, e.g. "Department of Forestry" -> "State Forestry
  Department"; slugs, codes, keys and every other line are unchanged), **0 deleted**. Unresolved
  report: 9 -> 8 appropriations (HB 5031 now joins; SB 1165, in section 0, now resolves in
  the registry). Crosswalk: no entry moved; `--verify-registry` passes against ERF 6f139e5.
  - **A registry change that would have deleted 12 joins.** ERF moved "State Forestry
    Department" and "Department of Land Conservation and Development" out of `aliases` and
    into `name`, so with the generator keyed on `oar_name` and aliases only, those 12 joins
    (6 Forestry, 6 DLCD) stopped being produced although no bill's wording changed. The
    resolver now also reads the registry's `name`, last and never over another body's key
    (no collisions in the registry). That reverses the earlier rule "`name` must not be a
    join key" (`test_statutory_name_is_not_the_join_key`); owner to confirm. The alternative
    is for ERF to keep those names as aliases.
  - `pinned_by` was left as it was; see the comment in `_meta/erf-registry-pin.yml`.

### Removed
- 2026-12-03 — **388 joins retired: a join is built only for a bill with an Enrolled document
  on file (#84).** Of the 648 join documents, 388 rested on a bill whose sibling measure
  document (`bill_text_versions_available`) has no Enrolled entry, and each said the bill
  "appropriates" to an agency beside that agency's real spending. Owner decision: such a bill
  gets no join. `joins/` now holds 260 documents (419 entries); the 260 that remain are
  byte-identical to before. `build_joins.py` now deletes the generated joins it no longer
  produces, instead of leaving them for a hand `rm`. 469 of the 740 appropriation documents
  have no Enrolled document on file (271 do); none has an unknown state.
  - **What the mirror knows, and what this corpus says about it.** The legislature mirror
    keeps only whether an Introduced and an Enrolled document of each measure are on file; it
    drops every other version. So the corpus says exactly that: "The legislature mirror has no
    Enrolled document on file for this measure"; an Enrolled document means the bill passed
    both chambers; with none on file no join is built. It does not say how far the bill got,
    does not say the bill died, and uses "enacted", "signed", "vetoed" and "became law" nowhere
    as a claim. (The first draft of this change said "NEVER ENROLLED - INTRODUCED VERSION
    ONLY" and that the mirror "records which text versions exist"; both overstated the sibling
    and are gone from every document, the report, the tools and the docs.) The machine fields
    keep their names: `enrolled` and `bill_text_versions_available` (the sibling's own field).
  - **The bill documents stay and say so.** Each of the 469 opens with a NO ENROLLED DOCUMENT
    ON FILE banner and carries `enrolled: false`. Their summary no longer says the bill
    "appropriates": the sentences that asserted it (the "appropriates in N separate sections"
    line on 51 documents, "appropriates to MULTIPLE recipients" on 1, and the blank-amount and
    modifies-prior-laws notes) are conditional on the Enrolled document and describe "the
    mirrored text" otherwise. Outside table rows and frontmatter, the only remaining
    "appropriates / appropriated" in the 469 are the measure's own catch line quoted verbatim
    (457 documents, plus one catch line that wraps onto a second line) and the bill's own
    "appropriated to ______" quoted on the 62 blank-recipient templates: 0 assertions. The 271
    others carry `enrolled: true` and are otherwise unchanged. All 146 documents with a blank
    amount are among the 469.
  - **A session still running is not a session with no enrolled bills.** New reviewed file
    `_meta/closed-sessions.yml` lists the 16 sessions whose mirror is treated as final, each
    with the latest `retrieved` date and latest `measure_modified_date` computed from the
    sibling by `extract_appropriations.py --closed-session-basis` (not typed). A bill in a
    session not listed, with no Enrolled document on file, is `enrolled: null` with
    `enrollment_unknown_reason: session not confirmed closed`: no join, listed in section 0b,
    never in section 0. An Enrolled document is positive evidence and counts in any session.
    `extract_appropriations.py --check --sibling` fails a listed session whose recorded dates
    no longer match the sibling, and a document whose `enrolled` disagrees with the sibling
    and the file.
  - **The drop is listed.** `_meta/unresolved-agencies.md` section 0 names the 465 in-window
    bills with no Enrolled document on file by id; section 0b is the (empty) list of bills of
    unknown enrollment, with a reason column. Sections 1-4 list only enrolled bills (9). Both
    tables carry a `resolves in registry` column: the crosswalk orphan check
    (`link_agency_registry.py`) accepts an `unmapped` reason for a body named only by an
    unjoined bill only when that column says `no`, so the gate is exactly as strict as before
    for every entry except those that exist only because of such bills (5 today: State
    Workforce Investment Board, Oregon Ocean Science Trust, Oregon Climate Authority, State
    Workforce and Talent Development Board, Office of Child Care).
  - **Gates.** `build_joins.py --check` fails a join whose bill is not `enrolled: true`, and
    now has one test per field of `check_coverage` (`fiscal_years`,
    `fiscal_years_not_mirrored`, `biennium_fiscal_years`; each fails when its comparison is
    removed). `prune_stale` deletes only files that are generated joins (a join id as the file
    name and the same `id` and `appropriation_document`/`joins` keys inside), never another
    `.md`, and a run that would retire more than max(5, 10%) of the joins on disk stops before
    writing or deleting anything unless given `--allow-prune`. **How the flag was used:** it
    was not. The 388 retirements above were made by the first draft of this change, which had
    no guard; under the guard the same run (388 of 648, far over the limit of 64) would be
    refused until `--allow-prune` is passed. The final regeneration retired 0 joins.
  - **Tools and exports.** `join_lookup` on a bill with no Enrolled document (by appropriation
    id or measure id) answers `found: false, enrolled: false` with the reason; every join
    record carries `bill_enrolled`. `get_document`'s `review_status` carries `enrolled`, the
    documents on file and the statement for every appropriation document, whether or not a
    person has reviewed it (review status and enrollment are independent facts).
    `_meta/line-items.json` rows carry `bill_enrolled`. `_meta/vendor-concentration.json` now
    takes an agency's registry slug from the crosswalk instead of from a join document (two
    agencies would otherwise have lost theirs), which also fills the slug for 24 agencies that
    had none: 187 of 624 rows change null -> slug, none changes the other way, and 9 stay null.
  - **Numbers re-measured.** README, llms.txt and the `build_joins.py` docstring say 260 joins
    (101 partial: 51 for 2025-27, 50 for 2017-19), 54 agencies, 16 sessions (the README said
    18), 146 blank-amount bills (it said 142), and 6,096 quoted lines. `STATUS.md` and
    `_meta/graph.json` are regenerated (1,628 documents, down from 2,016).

### Source-Updated
- 2026-12-02 — **FY2026 agency expenditures mirrored: 89,883 rows, $35,627,950,026.52,
  80 new agency-year documents.** `data.oregon.gov` dataset `y9g9-xsxs` gained fiscal year
  2026 (rows updated upstream 2026-11-21), and the weekly `live-reconciliation` job failed
  from 2026-11-24 on `expenditures-2026.parquet missing`. The mirror is now 758,789 rows
  totalling $235,229,450,497.49 in eight files, and `expenditures/` holds 624 documents
  (82 agencies × 8 years less 32 agency-years with no spending). FY2019–FY2025 still
  reconcile to the row and the cent and were not refetched.
  - **Upstream publishes no budget class label on two thirds of FY2026.** `budget_class_1`
    is absent from 59,393 of the 89,883 rows: every row of 76 of the 80 agencies, no row
    of the other four, and no row of any earlier year. `build_documents.py` crashed on it.
    It now prints the code with "(no label published)" and a sentence saying so. It does
    not borrow a label from another year: codes `4425`, `4700` and `5650` each carry two
    labels across FY2019–FY2025. The dataset document records this as a measured quirk.
  - **A year that was not refetched keeps its fetch date.** The manifest had one
    `mirrored_at` for every file, so adding a year would have restamped all 544 existing
    documents as retrieved today. Each file entry now carries its own `mirrored_at`
    (2026-07-28 for FY2019–FY2025, 2026-12-02 for FY2026) and each document's `retrieved`
    reads it. The 80 FY2025 documents change by one line, a `related` link to FY2026.
  - **One new agency name string.** Agency `833` is `HEALTH RELATED LICENSING BRDS` in
    FY2026 and `HEALTH RELATED LICENSING BRDs` before. `_meta/agency-crosswalk.yml` records
    the new spelling as unmapped for the reason already recorded on the old one.
  - **Figures the dataset documents quote were re-measured**, live for the two datasets
    that are not mirrored: lottery 6,503 rows / $1,016,573,532.95 / 215 negative / `Oregon`
    1,505 rows (were 5,702 / $849,423,778.83 / 182 / 1,083); expenditures 84 name strings,
    105,647 vendor strings, largest single expense $5,701,313,581.00; `vendor_st` is absent
    from about 38% of rows, not "roughly 30%" (it was 37.7% before FY2026 as well).
  - **Not done here: joins.** `build_joins.py` still covers FY2019–FY2025, so the 2025–27
    appropriations are not yet joined to FY2026 spending. README and the generator say so.

### Added
- 2026-12-03 — **The 2025–27 appropriations are joined to FY2026 spending (#82): 474 → 648
  join documents, 854 → 1,028 join entries, 55 → 56 agencies (the README's 36 was stale; the one agency new here is 143, Legislative Policy and Research Committee), seven → all eight mirrored
  fiscal years.** Of the 190 appropriations whose biennium is entirely after FY2025 (184
  "beginning 2025", 6 "ending 2027"; the issue's 192 and the README's 196 were both stale
  — 196 was these 190 plus 2 that end before FY2019 and 4 with no biennium), 174 name a
  recipient that resolves through the ERF registry to an agency already in
  `_meta/agency-crosswalk.yml` and now have a join document; 0 resolved to an agency
  missing from the crosswalk. 16 stay unjoined and are recorded in
  `_meta/unresolved-agencies.md`: 11 bills that leave the recipient blank, 2 naming
  "Oregon Public Defense Commission" (a probable name variant of DAS 404, left for a human
  to confirm in the registry), 2 naming bodies the registry holds with no DAS number
  (Invasive Species Council) or not at all (Ocean Science Trust), 1 Emergency Board. No
  crosswalk entry was added and the ERF pin (`_meta/erf-registry-pin.yml`) is unmoved.
  - **The join window is read from the manifest, not a literal.** `MIRROR_YEARS =
    set(range(2019, 2026))` is now `mirrored_years()` over
    `data/expenditures/manifest.json`, so mirroring FY2027 widens it with no code edit.
    `tests/test_join_window.py` covers a fully mirrored, a half mirrored and an unmirrored
    biennium.
  - **A join over part of a biennium says so.** 2025–27 has FY2026 actuals and no FY2027, so
    its 174 joins carry a PARTIAL BIENNIUM banner, a title reading "FY2026 only (partial
    biennium FY2026–FY2027)", and `biennium_coverage: partial`, `biennium_fiscal_years`,
    `fiscal_years_not_mirrored` in frontmatter. No document offers a spent-to-appropriated
    ratio. The fields appear only on partial joins, so the 380 whole-biennium joins are
    byte-identical. `--check` re-derives coverage from the bill and manifest and fails a
    partial join that does not say so, and a whole one marked partial. `join_lookup`
    returns `biennium_coverage` on every join and adds a warning when any hit is partial.
  - **94 existing 2017–19 joins changed, for the same reason.** The mirror starts at
    FY2019, so a biennium of FY2018–FY2019 was already being joined to FY2019 alone, with
    the title "FY2019–FY2019" and no word that FY2018 was missing. The same rule now covers
    it; those 94 documents gain the banner, a corrected title and the three fields. Their
    spending figures are unchanged.
  - **Re-measured and regenerated:** README coverage table (544 → 734 overlapping, 473 →
    648 joined, 71 → 86 unresolved of which 51 → 62 blank-recipient, "150 can never be
    joined" → 6), `build_joins.py` docstring and its `join_lookup` note, `llms.txt`,
    `_meta/unresolved-agencies.md` (also picks up the crosswalk's recorded reasons, which
    the 2026-08-31 copy predated), `_meta/graph.json`, `_meta/vendor-concentration.json`
    (agency 143's slug is read from joins; it now has one), `STATUS.md` (1,842 → 2,016
    documents). `tests/test_agency_crosswalk.py`: DEQ's floor 21 → 23 (two 2025–27 joins).
    `tests/test_hybrid.py`: the "no join is not no relationship" case moved from HB 2408
    (now joined) to HB 5006 (Emergency Board).

- 2026-08-22 — **`_meta/agency-crosswalk.yml`, and `src/link_agency_registry.py` to keep
  it honest** (OregonAI/oregon-budget#23). Before this, 474 documents carried an
  `agency_registry_slug` with no recorded warrant and the 83 agency name strings the
  expenditure feed publishes had no recorded resolution in either direction — an agency
  correctly absent from the registry by construction and one nobody had checked were the
  same state. Now: 81 of the 83 map to a registry slug with a stated `basis`, and 9
  strings are recorded as `unmapped`, each with a reason AND a `basis` of `reviewed` or
  `not-reviewed` so the two states cannot be read as one. **Of those 9, exactly 1 (the
  Emergency Board) carries a researched reason; the other 8 are recorded as NOT YET
  REVIEWED**, which is a different, honest state and is the whole point of the file.
  `--check` runs per-PR from committed data alone; `--verify-registry` resolves every slug
  and DAS number against the sibling and exits 2, never 0, when it is absent.
- 2026-08-22 — **`agency_registry_basis` and `agency_registry_basis_key` on all 474
  slugged join documents.** The slug said which agency; nothing said why that answer was
  right. `src/build_joins.py` now writes both at build time from the crosswalk and
  `--stamp` backfills documents built before it existed, so one file answers and both
  writers read it. `--check` fails if a stamped document and the crosswalk disagree,
  which is the gate that was missing while the same fact was asserted in two places.
  The KEY is there because two different resolutions of one body meet in a join: the
  document's slug came from matching the bill's `appropriated_to` wording against the
  registry, while the basis beside it is the crosswalk's warrant for the expenditure
  feed's spelling of the same body. They agree, and `--check` fails if they stop
  agreeing — but a basis carrying no key would read as a description of the resolution
  it is not about.
- 2026-09-10 — **536 of 544 expenditure documents now carry `agency_registry_slug` /
  `agency_registry_corpus` / `agency_registry_basis` / `agency_registry_basis_key`**
  (OregonAI/oregon-budget#42). `_meta/agency-crosswalk.yml` had resolved 81 of 83
  expenditure agency strings to a registry slug since #23, and every resolution was
  verified against ERF — but none of it reached `expenditures/*.md`, so
  `documents_by_agency` answered only from `joins/`'s 474 documents and DEQ's own seven
  agency-year spending documents appeared under no agency at all.
  `src/link_agency_registry.py --stamp` now writes the same four fields onto an
  expenditure document that it already writes beside a join's slug, keyed on
  `agency_code` (the DAS number) rather than a bill match, since an expenditure document
  has no bill to resolve against; `src/build_documents.py` writes them at generation time
  too, from the crosswalk alone (no ERF sibling needed to build), so a rebuild does not
  regress the stamp. Re-measured after stamping: a full `python3 src/build_documents.py`
  regenerate reproduces the 544 stamped documents byte-for-byte (empty diff). The
  remaining 8 documents (the 2 `unmapped` agency strings) are unchanged, not guessed at.
  **`documents_by_agency('department-of-environmental-quality')` moves from 13 (joins
  only) to 20 (13 joins + DEQ's 7 expenditure documents)** — #23's verification pinned 13
  and said this number SHOULD change when #42 landed; it has, deliberately, and is
  re-measured and locked in by `tests/test_agency_crosswalk.py`'s
  `test_documents_by_agency_floor_for_deq_now_includes_its_spending`.
- 2026-09-10 — **`joins/` gets a standing currency gate in CI's `generated` job, and
  `_meta/erf-registry-pin.yml` pins the ERF commit it regenerates against**
  (OregonAI/oregon-budget#52). `build_joins.py --check` only ever verified referential
  integrity — a different claim from "this is what the generator emits today" — and #50
  proved that second claim by hand (an empty diff over 474 files) with nothing to keep it
  true going forward. Unlike its four `generated`-job siblings, `build_joins.py` cannot
  regenerate offline: it needs ERF's agency registry, which is not committed here. A
  currency check against ERF's live `main` would conflate joins/ drifting from
  `build_joins.py` itself with ERF's registry simply having moved since the last
  deliberate regeneration — an expected, routine state, not a defect in oregon-budget, and
  the same "second source of truth that can only ever be stale" problem #37 already fixed
  one layer down in `ERF_REGISTRY_CANDIDATES`. So the `generated` job now checks out the
  commit recorded in `_meta/erf-registry-pin.yml` (pinned at
  `34930fcd55b30927d3b150dbe62f081f299600fd`, verified to reproduce today's committed
  `joins/` byte-for-byte), regenerates, and diffs — a red run means oregon-budget changed,
  never that ERF did. The pin is bumped only in the same PR that regenerates `joins/`
  against the newer commit, recorded in the pin file's own comment.

### Changed
- 2026-08-22 — **`_meta/unresolved-agencies.md` section 4 now renders the decision
  recorded in the crosswalk instead of stating a reason of its own** (the choice
  #23 asked to be made explicitly: the crosswalk is the source of record, the generated
  report reports against it). Its previous section text was one fixed paragraph printed
  over every name whose fuzzy overlap fell below the suggester's threshold, asserting that
  those bodies issue no administrative rules — a bucket label being read as a finding
  about each body in it, and it reasoned about "the Governor's office and the
  legislative-branch bodies", neither of which the bucket has contained since those names
  started resolving. The section now states only what it measures.
- 2026-08-27 — **All 474 published join documents' agency-identity line, and both code
  readers of ERF's registry in this repo, switch from `budget_agency_code` to
  `das_agency_number`** (OregonAI/oregon-budget#49). ERF's ADR 0003 renamed the registry's
  hand-reviewed budget code field because the number identifies a body in the state's
  financial administration and says nothing about whether it spends money, and deprecated
  the old name as an alias — writing both today and asserting them equal (measured on the
  real registry: 80 organizations carry both, zero disagree). oregon-budget was the last
  reader of the old name on the platform, so this is a hard switch with no fallback:
  `src/build_joins.py`'s `erf_agencies()`/`build()` and `src/link_agency_registry.py`'s
  `registry_index()` — a second, independent reader this ticket's own fleet survey missed
  on first pass — both now read `das_agency_number` only. Regenerated against the real ERF
  registry checkout: `grep -l budget_agency_code joins/*.md` goes 474 → 0,
  `grep -l das_agency_number` goes 0 → 474, one hunk per file, no document added or
  removed. `--check` is unaffected (474 documents, 854 join entries, clean) — it asserts
  referential integrity only and never reads the registry either way. The generated
  `_meta/unresolved-agencies.md` report's separate, non-CI-gated `budget_agency_code`
  reads are tracked as oregon-budget#53, out of this change's scope. The At-a-glance
  sentence's spaced English phrase "budget agency code `NNN`" is unchanged by design — the
  ticket's own Implementation Decision names only "the agency-identity template line",
  which is the `- Agency identity: ...` bullet, not this descriptive prose.
- 2026-08-30 — **`unresolved_report()`'s `suggest()` switches from `budget_agency_code` to
  `das_agency_number`, and `_meta/unresolved-agencies.md` is regenerated** (OregonAI/oregon-budget#53,
  the read #49 tracked as out of its own scope). `suggest()` reads the registry's raw YAML
  directly rather than through `erf_agencies()`, so it was the one reader #49's hard switch
  missed; on a registry carrying only `das_agency_number` (the post-migration shape), every
  truthy check on the retired key came back `None` and a genuine name variant fell out of
  "## 2. Probable name variant" into "## 3. ... cannot join". The report's own prose (module
  intro, section 2/3 headings and table headers, the stdout summary, and the
  `erf_agencies()` docstring) is switched too — all now read `das_agency_number`; the
  dual-key detection at lines 112/116 that intentionally still checks both names is
  untouched. Section 3's explanation was also reworded: it previously said a body carries no
  code "because the expenditure data records no separate spending line for it", a causal
  claim ADR 0003 rules out in general (`das_agency_number` "says nothing about whether it
  spends money" — thirteen semi-independent bodies carry one and are explicitly outside the
  state's accounting system). It now says the absence means ERF does not track the body as
  distinct in the state's financial administration, typically because it is a sub-unit
  funded through its parent. Regenerated against the real ERF registry: the diff is exactly
  the terminology/prose lines above, with `**70 appropriations**`, `**11 distinct names**`,
  and the `**4 appropriations**` in section 3 all unchanged, confirming a pure wording fix
  with zero effect on which appropriations land in which bucket. Two new tests
  (`tests/test_registry_join.py`) use a `das_agency_number`-only registry fixture, because
  the real registry dual-writes both keys today and would pass unfixed code too.

### Fixed
- 2026-09-10 — **Review follow-up on #42/#52: the committed tree is now a fixed point of
  `--stamp`, `_meta/corpus.yml`'s document-count comment is re-measured, `joins/`'s
  currency gate closes an untracked-file hole and actually calls the function its guard
  documents, and a LOST stamp is now caught by `--check`.** A two-axis review found that
  `expenditure_registry_fields()` and `stamp()` wrote the four `agency_registry_*` fields
  in two different orders (slug/corpus/basis/basis_key vs. slug/basis/basis_key/corpus):
  running `--stamp` on the just-committed tree reordered all 536 stamped expenditure
  documents (536 insertions/536 deletions, reproduced and confirmed here), a second
  `--stamp` was then a no-op, and a following rebuild flipped all 536 back. Both writers
  now emit one order (matching `build_joins.py`'s own), `stamp()` and `stamp_expenditures()`
  share one `splice_fields()` helper instead of two hand-rolled ones, and
  `expenditures/*.md` is regenerated to the converged order — verified: `--stamp` on the
  regenerated tree now reports "0 (re)stamped", locked in by
  `test_stamp_round_trips_the_committed_tree_to_a_fixed_point`.
  `_meta/corpus.yml`'s `issuing_body_slug_field` comment still quoted #42's pre-stamp
  count (474 of 1,762, "ALL of them under `joins/`"); re-measured from committed
  frontmatter and corrected to 1,010 of 1,762 (474 joins + 536 expenditures), 80 distinct
  slugs re-verified against ERF's now-190-organization registry with zero problems.
  `joins/`'s new currency-check step (`git diff --exit-code -- joins/`) could not see an
  untracked file the generator might add; it now stages first (`git add -A`) and diffs
  the cached tree — verified: an extra untracked file in `joins/` now fails the gate,
  where it previously passed silently. `pinned_registry_ref()` was dead production code
  reachable only from tests, contradicting its own docstring's claim that "CI checks out"
  the ref it returns; `build_joins.py --print-pin` is the real call site now, and
  `ci.yml`'s pin-reading step uses it instead of an inline `python3 -c` YAML read.
  Lastly, deleting a stamp from a non-DEQ expenditure document previously left `--check`
  exiting 0 (it only ever inspected documents that already carried a slug); `--check`
  now also flags a mapped `agency_code` carrying no `agency_registry_slug` at all —
  verified against the real committed tree, then reverted with no working-tree change
  surviving that test. CONTRIBUTING.md's "commits carry an `Assisted-by:` trailer" line
  was stale against this repo's own history (`git log --all` shows zero uses, and every
  credited commit since #67 uses `Co-Authored-By:`/`Claude-Session:`); corrected to match
  actual practice rather than amending past commits to a convention this repo has never
  used.
- 2026-08-02 — **Un-stamped fabricated `last_verified`/`verified_by` on all
  1,761 stamped content documents** across `expenditures/`, `bills/`,
  `datasets/`, and `joins/`. Every stamp was an ingestion date ('2026-07-28'
  or '2026-08-02', matching the bulk-write dates) with `verified_by: @dzinck`
  written by the pipeline, not by a human reviewer. AGENTS.md rule 6 is
  explicit: these fields are set only by the human reviewer at approval —
  "a fabricated verification stamp is worse than an obviously-empty one."
  Both fields are now empty strings: schema-valid, read downstream as "never
  verified", which is exactly true. The one already-empty doc
  (`datasets/account-code-structure.md`) is untouched. This is the honest
  baseline for the M4 verification pilot; STATUS.md's freshness table now
  reports all 1,762 documents overdue instead of a fiction of one.
- 2026-08-02 — README's CI-check table described `build_documents.py --check` as
  re-deriving "all 544 documents" — accurate only for the agency-year root, and
  reading as a corpus total in a corpus of 1,762 documents. Rephrased to "every
  agency-year document" so the sentence stays true as counts move. `llms.txt`
  `## Contents` was still the template's empty stub (corpus-template#16); filled
  with annotated entries for the four content roots and the authority graph.
