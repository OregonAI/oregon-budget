# Unresolved agencies

_Generated 2026-12-03 by `python3 src/build_joins.py --unresolved-report`. Do not edit by hand._

**86 appropriations** across **12 distinct names** overlap the FY2019–FY2026 expenditure mirror (wholly or in part — a biennium the mirror holds only one fiscal year of counts) but name an agency that does not resolve against the sibling registry's `das_agency_number`, so no join was built.

Resolution is deliberately exact-only. A near-match attaches an appropriation to the wrong agency and the result reads as a finding — which is how the *Legislative* Revenue Office once got matched to the Department of Revenue. Everything below stays unjoined until a human confirms it.

## 1. The BILL leaves the recipient blank — nothing to fix

**62 appropriations.** The text reads `appropriated to ______`. These are HB 5000-series budget templates whose agency has not been filled in yet, so no agency could be extracted because **the bill names none**. Not a parser defect and not a registry gap — there is no fix, only accurate reporting.

| captured value | appropriations | example bill |
|---|---:|---|
| `(empty)` | 62 | `appropriations-2017r1-hb5046` |

## 1b. Extraction genuinely failed — the parser

**0 appropriations.** The bill names an agency and `APPROPRIATED_TO` failed to capture it. This is parser work in `src/extract_appropriations.py`.

_None._

## 1c. The bill only MODIFIES prior session laws — the null is accurate

**2 appropriations.** These bills increase, decrease or amend amounts appropriated by earlier session laws ("is increased by $X", "Section 3, chapter 598, Oregon Laws 2023, is amended to read"). The recipient of each amount lives in the amended chapter, not in this bill's own text — no agency name exists here to extract. Joining these means resolving the amended chapter first, which is future work, not parser work.

| appropriations | example bill |
|---:|---|
| 2 | `appropriations-2020r1-hb5204` |

## 1d. Multi-recipient itemization — no single recipient exists

**1 appropriations.** The bill appropriates to several bodies in one itemized list ("(1) To the Housing and Community Services Department: ..."). A single `appropriated_to` cannot carry that without attributing the whole bill to one recipient; the names are recorded per document under `recipients_in_itemization`. Per-recipient joins need the join model to carry them — an honest none beats a wrong one.

| recipients (from the bill) | appropriations | example bill |
|---|---:|---|
| Housing and Community Services Department; Department of Land Conservation and Development | 1 | `appropriations-2023r1-hb2983` |

## 2. Probable name variant — needs a human to confirm

**2 appropriations.** A registry entry with a `das_agency_number` looks like the same body, usually differing only in word order ("State Forestry Department" vs "Department of Forestry"). **Suggestions are unverified** and were produced by exactly the fuzzy matching `resolve_agency` refuses to apply. Confirm one by recording it in the sibling's registry, not by loosening the matcher.

| bill says | appropriations | suggested registry entry | code | overlap |
|---|---:|---|---:|---:|
| Oregon Public Defense Commission | 2 | `office-of-public-defense-services` | 404 | 0.67 |

## 3. In the registry, but no `das_agency_number` — cannot join

**5 appropriations.** The body has a registry entry, so this is NOT a missing agency. It carries no `das_agency_number` — ERF does not track it as a distinct body in the state's financial administration, typically because it is a sub-unit funded through its parent rather than because it fails to appear in the expenditure mirror. Nothing to join to; adding one would mean inventing it.

| bill says | appropriations | registry entry (no `das_agency_number`) |
|---|---:|---|
| Youth Development Division | 2 | `oregon-department-of-education-youth-development-division` |
| Invasive Species Council | 2 | `department-of-agriculture-oregon-invasive-species-council` |
| Oregon Patient Safety Commission | 1 | `oregon-patient-safety-commission` |

## 4. No registry counterpart

**14 appropriations.** The exact-only matcher resolved none of these names against the registry, and the content-word suggester below found nothing close enough to propose. THAT IS ALL THIS SECTION MEASURES. Whether a body is absent because it issues no administrative rules and so holds no OAR chapter — the registry is keyed on chapter assignment — or because nobody has looked, is a decision, and decisions live in `_meta/agency-crosswalk.yml`. The last column is that file's, rendered here rather than restated: `reviewed` means somebody established why there is no counterpart, `not-reviewed` means the mechanical check found none and nobody has established why.

| bill says | appropriations | closest registry entry (no code / low overlap) | recorded decision (`_meta/agency-crosswalk.yml`) |
|---|---:|---|---|
| Emergency Board | 7 | — | `reviewed` — The Emergency Board is a contingency fund that disburses through other agencies, so it issues no administrative rules, holds no OAR chapter, and does not appear in a registry keyed on chapter assignment. Absence here is a fact about the registry's scope, not a gap to fill. |
| Oregon Ocean Science Trust | 2 | — | `reviewed` — Established by ORS 196.565 as a seven-member appointed body (ORS 196.565 to 196.573). It issues no administrative rules and holds no OAR chapter -- it is named in the Department of State Lands' rules (OAR 141-141-0100, 141-141-0120), which DSL issues. A body that issues no rules correctly does not appear in a registry keyed on chapter assignment. |
| State Workforce Investment Board | 1 | — | `reviewed` — The predecessor name of the State Workforce and Talent Development Board. It appears in no current ORS section and no OAR rule; the successor name appears in 31 ORS sections. Neither holds an OAR chapter -- the board's programs are established in the Higher Education Coordinating Commission (ORS 660.380, ORS 660.400), which issues the rules. A board that issues no rules has no chapter and correctly does not appear in a registry keyed on chapter assignment. The renaming act was not identified and is deliberately not cited. |
| Oregon Climate Authority | 1 | — | `reviewed` — No such body was ever created. The single appropriation naming it, HB 5044 (2019 regular session), was never enacted -- it carries no chapter number, no effective date, and remains in the Joint Committee on Ways and Means; only an Introduced version exists. Its companion policy bill, HB 2020 (2019), would have established a "Climate Policy Office" within the Department of Administrative Services -- a differently named body inside an existing department -- and was also not enacted. The string appears in no ORS section and no OAR rule. There is no registry counterpart because there is no body, not because the registry missed one. |
| State Workforce and Talent Development Board | 1 | — | `reviewed` — Current name of the body formerly called the State Workforce Investment Board (see that entry). Named in 31 ORS sections; holds no OAR chapter of its own -- its programs are established in the Higher Education Coordinating Commission (ORS 660.380, ORS 660.400), which issues the rules. Absence from a chapter-keyed registry is correct by construction, not a gap. |
| Office of Child Care | 1 | — | `reviewed` — A division within the Department of Early Learning and Care, since renamed -- OAR 414-061-0020 states that the Child Care Licensing Division "is the division within the Department of Early Learning and Care formerly known as the Office of Child Care (OCC)". It holds no OAR chapter of its own; it is named in other bodies' chapters (407, 411, 413, 414, 581), and DELC -- which ERF carries as oregon-department-of-education-early-learning-division (DAS 588, OAR chapter 414) -- issues the rules that govern it. The registry is keyed on chapter assignment, so a division inside a chapter-holder correctly has no entry of its own; mapping this string onto DELC would attribute the parent's rulemaking to one of its divisions. |
| Elliott State Research Forest Authority | 1 | — | `reviewed` — A real, funded body -- its appropriation, HB 5048 (2023 regular session), was enacted as Oregon Laws 2023 chapter 463, effective 2024-01-01. It holds no OAR chapter of its own: the statutes ERF mirrors (ORS 273.830 to 273.840) govern the Elliott State Research Forest and assign management to the State Land Board, and the only rule naming it is in OAR chapter 141, the Department of State Lands. A body that issues no rules under its own chapter correctly has no entry in a registry keyed on chapter assignment. This is NOT the Oregon Climate Authority case: that body was never created; this one exists and is funded, and simply does not hold a chapter. |

---

Appropriations whose biennium falls OUTSIDE FY2019–FY2026 are not listed here — they cannot be joined regardless of agency, because the expenditure mirror does not reach those years. See the README's coverage table.
