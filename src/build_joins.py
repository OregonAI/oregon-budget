#!/usr/bin/env python3
"""Build joins/*.md — appropriation documents mapped to the spending data, and CHECK them.

  python3 src/build_joins.py            # write the join documents
  python3 src/build_joins.py --check    # referential integrity; write nothing

THE `joins:` FRONTMATTER FIELD IS VALIDATED FOR SHAPE ONLY. The toolkit's schema requires
{document_id, dataset, key} on each entry and nothing anywhere reads it — no CLI resolves
a document_id, no validator confirms a key exists. A join block can therefore point at
documents that do not exist and dataset keys that match nothing, and every gate in this
platform stays green. Referential integrity here is ours to write, which is what `--check`
is.

WHAT AN APPROPRIATION-TO-SPENDING JOIN IS NOT
---------------------------------------------
It is NOT "appropriated $X, spent $Y". An appropriation goes to an agency for a stated
purpose; the expenditure data records that agency's TOTAL spending, from every funding
source, at vendor-transaction grain. HB4041 appropriates to Business Oregon, and Business
Oregon's recorded spending in the same years is many times larger and mostly unrelated.
Presenting the two figures side by side as though one accounts for the other is precisely
the "wrong join silently fabricates fiscal claims" failure this corpus was designed
against, and it is the easiest possible mistake to make with this data.

So a join document says: this appropriation was made to this agency, that agency's
spending in the covered fiscal years is this, and THE SECOND DOES NOT ACCOUNT FOR THE
FIRST. The link is entity-and-period, not dollars.

A JOIN IS BUILT ONLY FOR A BILL THAT HAS AN ENROLLED DOCUMENT ON FILE (owner decision
2026-12-03, oregon-budget#84). Saying "HB 2408 appropriates to X" beside the agency's real
spending states something the legislature mirror gives no sign of: for 469 of the 740
appropriation documents the sibling's measure document (`bill_text_versions_available`)
has no Enrolled entry. That field holds only whether an Introduced and an Enrolled document
are on file -- the sibling drops every other version -- so it cannot say how far a bill got.
An Enrolled document means the bill passed both chambers; the mirror does not record the
Governor's action, so nothing here says "enacted" or "signed". The bill's document stays in
bills/ and says so (`enrolled: false`, a NO ENROLLED DOCUMENT ON FILE banner); `plan_joins`
sorts every bill into exactly one outcome and `prune_stale` deletes the generated join
documents a run no longer produces, so nothing is retired by hand and nothing can be
recreated by the next run (it refuses an unusually large retirement without
`--allow-prune`). A bill with no version list, or in a session not listed in
`_meta/closed-sessions.yml`, is UNKNOWN: it gets no join either (an honest none beats a
wrong one) and is reported apart.

THE COVERAGE IS PARTIAL, AND SAYING SO IS THE POINT
---------------------------------------------------
Re-measured 2026-12-03 over the 740 appropriation documents in bills/ (oregon-budget#82 and
#84; the 2026-09-04 note said 192 fell after the mirror and the README said 196 -- both
counted a mirror that stopped at FY2025, and neither survives FY2026 being mirrored):

    734  biennium overlaps FY2019-FY2026   -> inside the expenditure mirror, wholly or in part
      6  entirely outside it               (2 end before FY2019, 4 record no biennium)
    465  of the 734 no Enrolled document   -> no join, by decision (section 0 of the report)
    269  of the 734 have an Enrolled document

The window is the manifest's (see `mirrored_years`), not a literal, so a refresh that adds
FY2027 widens it with no edit here. Of the 269 enrolled bills inside, a recipient that
resolves to an agency code gets a join document. A bill that appropriates to several bodies
gets one per body and biennium (oregon-budget#85): 267 of the 269 bills have at least one, 432
documents and 715 entries at the time of writing, every one checked by `--check`. The other 2
bills get none (1 names a body with no registry counterpart; 1 only restates earlier Acts), and 49
bill/recipient pairs name a body that does not resolve, 47 of them on a bill that was joined
to its other recipients -- all recorded with a stated reason rather than guessed:
`--unresolved-report` writes _meta/unresolved-agencies.md with the breakdown (29 name the
Emergency Board, which has no registry counterpart; 16 are probable name variants awaiting a
human; 2 are in the registry by name with no das_agency_number; 1 has no counterpart; 1 only
restates earlier session laws).

WHAT IS READ. Only "there is appropriated to <body> ... the amount of $N" sections credit a
recipient. An expenditure limitation, a section that "is amended to read" an earlier Act's
section, and an adjustment ("is increased by", "is decreased by") credit none; adjustments are
NOT read at all and are counted per bill in report section 5.

PARTIAL BIENNIUMS. A biennium is two fiscal years and the mirror may hold only one of them:
2025-27 has FY2026 and no FY2027; 2017-19 has FY2019 and no FY2018. 147 of the 432 joins
are such (79 and 68). They are joined to the year the mirror has and say so three ways --
a PARTIAL BIENNIUM banner at the top of the document, the title ("FY2026 only (partial
biennium FY2026-FY2027)"), and the frontmatter fields `biennium_coverage: partial`,
`biennium_fiscal_years` (the whole biennium) and `fiscal_years_not_mirrored`. Those fields
appear ONLY on a partial join; a join over a whole biennium carries none of them, which is
what keeps the 285 other documents free of them. `--check` re-derives the coverage from
the bill and the manifest and fails a join that is partial and does not say so, or says so
and is not. No document, here or in the MCP tool, offers a spent-to-appropriated ratio.

A YEAR IN PROGRESS IS NOT A YEAR HELD (oregon-budget#87). `mirrored_years` counts a fiscal
year only when its file was fetched at least YEAR_CLOSE_MARGIN_DAYS after the year closed (or
the manifest says `complete: true`). If the dataset ever carries part of FY2027 before it
closes, the 2025-27 joins stay PARTIAL: the part-year rows are not counted, and the banner and
`fiscal_years_in_progress` say which year is in progress. `--check` fails a join that does not.

Do not trust these numbers over the live ones: `python3 src/build_joins.py --check` prints
the join count and `--unresolved-report` the rest. They are here so the denominator is
stated next to the claim, not so the claim outlives the data.

Reporting a join layer without that denominator would imply coverage this corpus does not
have.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BILLS = ROOT / "bills"
OUT = ROOT / "joins"
GLOB = str(ROOT / "data" / "expenditures" / "*.parquet")
# The sibling's agency registry, which carries the hand-reviewed das_agency_number.
# Found beside this repo under the upstream repo's current name. Override with --registry.
#
# oregon-budget#37: this list used to also try `oregon-policy-repo`, ERF's name before its
# rename -- sound while the two names meant the same content, but a fallback to a
# repository that was renamed away is not resilience, it is a second source of truth that
# can only ever be stale. Not repaired, because repairing it would keep the mechanism that
# caused the problem; the emptiness/staleness refusal in `erf_agencies` is the durable
# fix, and it holds for ANY candidate here, not just this one that got deleted.
#
# BUILDING needs this; --check does NOT, which is deliberate: referential integrity is a
# property of what was committed here and must be verifiable in CI without checking out a
# sibling. Only regenerating the joins requires the registry.
ERF_REGISTRY_CANDIDATES = [
    ROOT.parent / "executive-regulatory-frameworks" / "_meta/catalog/agencies.yml",
]


def default_registry() -> Path:
    return next((p for p in ERF_REGISTRY_CANDIDATES if p.is_file()),
                ERF_REGISTRY_CANDIDATES[0])


ERF_REGISTRY_PIN = ROOT / "_meta" / "erf-registry-pin.yml"


def pinned_registry_ref(path: Path = ERF_REGISTRY_PIN) -> str:
    """The ERF commit CI checks out before regenerating joins/ for the currency check
    (oregon-budget#52).

    joins/ needs the ERF sibling's agency registry to regenerate, unlike the four other
    generated-file checks in the `generated` CI job, all of which run fully offline from
    data committed in THIS repo. A currency check that read ERF's live `main` would
    conflate two different failure modes: joins/ drifting from build_joins.py itself (a
    template edit, a logic change -- the thing this gate exists to catch) and ERF's
    registry simply having moved since the last deliberate regeneration here (an
    expected, routine state, not a defect in oregon-budget). Pinning to a recorded commit
    separates them: CI checks out ERF at EXACTLY this ref, so a red currency check can
    only mean oregon-budget changed.

    Raises rather than defaulting to a moving ref -- `main`, or whatever
    `actions/checkout` picks with none given -- when the pin file carries no `ref`: that
    would silently re-adopt the live-registry coupling this pin exists to avoid.
    """
    data = yaml.safe_load(path.read_text(encoding="utf-8")) if path.is_file() else {}
    ref = (data or {}).get("ref")
    if not ref:
        sys.exit(f"{path} has no `ref` -- the joins/ currency check has nothing to pin "
                 f"the ERF sibling to, and checking out a moving ref would defeat the "
                 f"whole point of pinning one")
    return ref


MANIFEST = ROOT / "data" / "expenditures" / "manifest.json"


# A fiscal year ends 30 June of the year it is named for. The mirror's file for it counts as
# COMPLETE only when it was fetched at least this long after that (oregon-budget#87): the
# agencies keep posting to a year after it closes, and the dataset may carry a year in
# progress. 90 days is a CHOSEN margin, not a derived one: nothing in the data gives it (the
# dataset does not say when a year is final, no measurement of how late agencies keep posting
# was made, and FY2026 happened to be mirrored 155 days after it closed). It is a conservative
# round figure, one quarter, and changing it is a decision for the owner -- tests/
# test_part_year_mirror.py pins it at 89 / 90 days so a change cannot slip in as a tidy-up. This
# is the ONE place it is written. A manifest entry may say `complete: true|false` itself, which
# beats this inference.
YEAR_CLOSE_MARGIN_DAYS = 90


def _read_manifest(path: Path) -> list[tuple[int, dict]]:
    """[(fiscal year, manifest entry)], or exit with a message that names the file."""
    import json
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"{path} is missing -- run src/ingest_expenditures.py to mirror the "
                 f"expenditure data. Refusing to build joins without knowing which fiscal "
                 f"years the mirror holds.")
    except (ValueError, UnicodeDecodeError) as e:
        sys.exit(f"{path} is not valid JSON ({e}) -- re-run src/ingest_expenditures.py")
    try:
        return [(int(f["fiscal_year"]), f) for f in data["files"]]
    except (KeyError, TypeError, ValueError):
        sys.exit(f"{path} is malformed: expected {{\"files\": [{{\"fiscal_year\": ..., ...}}]}} "
                 f"as src/ingest_expenditures.py writes it -- re-run it")


def _is_complete(entry: dict, top_mirrored_at: str | None) -> bool:
    """Is this year's file known to hold a CLOSED year? Unknown is not complete: counting a
    year no one can vouch for is the defect this exists to prevent."""
    from datetime import date, timedelta
    if isinstance(entry.get("complete"), bool):
        return entry["complete"]
    fetched = entry.get("mirrored_at") or top_mirrored_at
    try:
        fetched_on = datetime.fromisoformat(str(fetched).replace("Z", "+00:00")).date()
    except ValueError:
        return False
    closes = date(int(entry["fiscal_year"]), 6, 30) + timedelta(days=YEAR_CLOSE_MARGIN_DAYS)
    return fetched_on >= closes


def _year_states(path: Path) -> tuple[frozenset[int], frozenset[int]]:
    import json
    entries = _read_manifest(path)
    top = json.loads(path.read_text(encoding="utf-8")).get("mirrored_at")
    done = frozenset(y for y, e in entries if _is_complete(e, top))
    return done, frozenset(y for y, _ in entries) - done


def mirrored_years(manifest: Path | None = None) -> frozenset[int]:
    """The COMPLETE fiscal years the expenditure mirror holds, read from its manifest.

    This used to be `set(range(2019, 2026))`, a literal that had to be edited by hand every
    time a year was mirrored -- and was not, for FY2026, so the 2025-27 appropriations sat
    unjoined (oregon-budget#82) while the spending they could be joined to was committed.
    The manifest is written by ingest_expenditures.py from the files it wrote, so the window
    cannot disagree with the data.

    A year the mirror holds only part of (fetched before it closed) is NOT in this set
    (oregon-budget#87): it would have turned the PARTIAL BIENNIUM banner off for a biennium
    whose second year is in progress. See `in_progress_years`.

    Exits with a message, not a traceback, when the manifest is missing or malformed, and
    rather than returning an empty set: an empty window would quietly join nothing and
    report every appropriation as outside the mirror."""
    path = manifest or MANIFEST
    years, _ = _year_states(path)
    if not years:
        sys.exit(f"{path} lists no complete fiscal years -- refusing to build joins "
                 f"against an empty mirror")
    return years


def in_progress_years(manifest: Path | None = None) -> frozenset[int]:
    """Fiscal years the manifest lists that are not (known to be) complete (#87)."""
    return _year_states(manifest or MANIFEST)[1]


MIRROR_YEARS = mirrored_years()
MIRROR_IN_PROGRESS = in_progress_years()
MAINTAINER = "@dzinck"
DISCLAIMER = "NON-AUTHORITATIVE"


def fy_span(years) -> str:
    """'FY2024–FY2025', 'FY2026', or runs joined by commas when the years have a gap:
    'FY2019–FY2022, FY2024–FY2026' (a mirror missing FY2023 must not read as continuous)."""
    years = sorted(years)
    runs, start = [], years[0]
    for prev, y in zip(years, years[1:] + [None]):
        if y is None or y != prev + 1:
            runs.append(f"FY{start}" if start == prev else f"FY{start}–FY{prev}")
            start = y
    return ", ".join(runs)


def mirror_span(mirror=None) -> str:
    return fy_span(MIRROR_YEARS if mirror is None else mirror)


def biennium_coverage(biennium_years, mirror=None) -> tuple[list[int], list[int], str]:
    """(fiscal years of the biennium the mirror holds, those it does not, 'full'|'partial'|'none').

    A biennium is two fiscal years. Joining it to the spending of only one of them is
    allowed -- the entity-and-period link is still true -- but the document MUST say so and
    carry it as a field, because a full-biennium appropriation read beside half a
    biennium of spending looks complete. 'none' is not joinable at all.
    """
    mirror = MIRROR_YEARS if mirror is None else mirror
    years = sorted(biennium_years or [])
    covered = [y for y in years if y in mirror]
    missing = [y for y in years if y not in mirror]
    if not years or not covered:
        return covered, missing, "none"
    return covered, missing, ("full" if not missing else "partial")


def erf_agencies(registry: Path) -> dict:
    """lower-cased join key -> the registry row (the whole organization entry), for ERF orgs
    carrying a das_agency_number. A row is keyed on its `oar_name`, every alias and, last, its
    `name`; see the end of this function for why `name` comes last.

    The codes are hand-reviewed in the sibling (src/link_budget_codes.py there). This
    corpus consumes them; it does not re-derive them, because a second fuzzy name match
    would reintroduce exactly the errors that review caught.

    KEYED ON `oar_name` AND ALIASES FIRST, `name` LAST (see the end of this function).
    ERF's ADR 0003 splits the registry's one name field in two: `name` becomes the body's
    STATUTORY name, while `oar_name` keeps the OAR chapter title and "remains the string
    OAR-derived joins must match". The strings this corpus resolves are `appropriated_to`
    lines lifted out of appropriation bills, which spell agencies the way the rules index
    does, so the join belongs on the `oar_name` side of that split. The two fields now
    differ for 18 coded bodies (measured against ERF 6f139e5, 2026-12-03), and a body whose
    former alias became its `name` must still resolve (oregon-budget#86), hence `name` as
    the key of last resort, never displacing another body's key.
    """
    if not registry.is_file():
        return {}
    orgs = yaml.safe_load(registry.read_text())["organizations"]
    # A registry that is PRESENT and PARSES but carries neither key this corpus resolves
    # against is not "no registry" -- it is a pre-migration checkout (oregon-budget#37: a
    # local clone parked before ERF's ADR 0003/0004, or any future drift of the same
    # shape). Filtering rows below would quietly hand back `{}`, which reads identically
    # to "the registry has no bodies", and the run would proceed to build joins from
    # nothing while every slug still looked plausible. Refuse instead, and name the file
    # actually read so the refusal cannot be mistaken for "no registry found".
    if orgs and not any(o.get("das_agency_number") or o.get("budget_agency_code")
                        for o in orgs):
        raise ValueError(
            f"{registry} has {len(orgs)} organization(s) but none carries "
            f"das_agency_number or budget_agency_code -- this is a pre-migration "
            f"registry, not a current one. Refusing rather than building joins from an "
            f"empty mapping.")
    out = {}
    for o in orgs:
        if not o.get("das_agency_number"):
            continue
        # A row with no `oar_name` is NOT OAR-joinable, and that is a legitimate registry
        # state, not a defect: 19 bodies hold no OAR chapter (ADR 0003 admits bodies on
        # enabling authority alone), so after #168 they have no chapter title to carry.
        # Such a body stays reachable by alias below, and otherwise lands in the unresolved
        # report — the visible state this corpus already keeps for "no counterpart".
        if o.get("oar_name"):
            out[o["oar_name"].lower()] = o
        # ALIASES are the sibling's curated assertion that these names denote the same
        # body — reviewed once there rather than fuzzy-matched here. This is the seam that
        # lets "State Forestry Department" resolve without loosening the matcher, and it
        # absorbs renames: a former name stays an alias, so historical bills keep
        # resolving after a body is renamed.
        for alias in o.get("aliases") or []:
            out[alias.lower()] = o
    # The STATUTORY `name` comes LAST and never displaces a key already held (oregon-budget
    # #86). The registry moved two former aliases ("State Forestry Department", "Department
    # of Land Conservation and Development") into `name`, so without this their 12 joins
    # vanished on the pin bump although the bills' wording had not changed. An exact match
    # to a name the registry records for the body is still not a guess.
    for o in orgs:
        if o.get("das_agency_number") and o.get("name"):
            out.setdefault(o["name"].lower(), o)
    return out


def load_registry_or_refuse(registry: Path) -> dict | None:
    """The one place --build and --unresolved-report both go to get (or refuse) the
    registry, so `erf_agencies`'s ValueError -- raised only since #37, when the
    pre-migration refusal was added -- has exactly one catch site instead of needing to be
    added at both call sites separately. (That ValueError is the actual reason this exists:
    at the base #37 replaced, the two callers' own emptiness checks were already identical,
    both guarded on `if not by_name`, and could not have diverged on any input.)

    Returns None, having already printed why, when the registry should not be used:
    present-but-pre-migration (`erf_agencies` raises, caught here and reported as
    `REFUSED`, naming the file actually read); present but resolving to no mapping this
    corpus can build from (`SKIPPED`, naming the file and noting it was found); or the file
    not existing at all (also `SKIPPED`, with a message that says so instead).
    """
    try:
        by_name = erf_agencies(registry)
    except ValueError as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return None
    if not by_name:
        if registry.is_file():
            print(f"SKIPPED: {registry} exists but no organization in it resolves to a "
                  f"das_agency_number mapping this corpus can build from. Join documents "
                  f"cannot be built without one, and this is NOT a pass.", file=sys.stderr)
        else:
            print(f"SKIPPED: no agency registry at {registry}. Join documents cannot be "
                  f"built without the hand-reviewed das_agency_number mapping, and this "
                  f"is NOT a pass.", file=sys.stderr)
        return None
    return by_name


def _norm(s: str) -> str:
    """Typographic normalisation only — never a semantic guess.

    Bills use a curly apostrophe ("Department of Veterans’ Affairs"); the registry uses a
    straight one. That is the same name rendered two ways, and treating it as a mismatch
    left 4 appropriations unresolved for a reason that has nothing to do with identity.
    """
    return s.replace("’", "'").replace("‘", "'").strip().lower()


def resolve_agency(name: str, by_name: dict):
    """Exact match only, over a few PROVABLY UNAMBIGUOUS spelling variants. Never fuzzy.

    A near-match here attaches an appropriation to the wrong agency, and the result reads
    as a finding. Unresolved is a reportable state; a guess is not.

    Each variant below was measured against the corpus before being added, and each
    resolves to EXACTLY ONE registry entry — verified, not assumed:

      registry ALIASES        the sibling's curated identity assertions, consulted first
                              via erf_agencies(); this is where a name variant SHOULD be
                              recorded rather than encoded as a rule here
      registry NAME           last resort, after oar_name and aliases. Collisions with another
                              row's key are gated by `link_agency_registry.py --verify-registry`
                              (CI runs it on every pin bump), not assumed away here
      "oregon X" / "X"        the registry is inconsistent about the prefix
      leading "State "        bills write "State Department of Agriculture" where the
                              registry writes "Department of Agriculture"; 38 appropriations
                              turned on this alone, all single-match
      curly -> straight quote see _norm

    DELIBERATELY NOT ADDED: word-order equivalence ("State Forestry Department" vs
    "Department of Forestry", 17 appropriations). It is almost certainly the same body, but
    "almost certainly" is how the Legislative Revenue Office got matched to the Department
    of Revenue in the sibling corpus. Those stay unresolved and reported until a human
    records the mapping, which is what the registry's das_agency_number exists for.
    """
    if not name:
        return None
    by_norm = {_norm(k): v for k, v in by_name.items()}
    k = _norm(name)
    for variant in (k, f"oregon {k}", k.removeprefix("oregon "), k.removeprefix("state ")):
        hit = by_norm.get(variant)
        if hit:
            return hit
    return None


def load_bills() -> list[dict]:
    out = []
    for p in sorted(BILLS.glob("*.md")):
        fm = yaml.safe_load(p.read_text().split("---\n", 2)[1])
        out.append(fm)
    return out


def enrollment_of(fm: dict) -> bool | None:
    """The bill document's `enrolled`: True, False, or None when absent or null.

    Written by extract_appropriations.py from the sibling's `bill_text_versions_available`
    and re-verified against the sibling by its `--check --sibling`. An absent key is
    UNKNOWN, never "not enrolled": a document written before the field existed says
    nothing either way.
    """
    v = fm.get("enrolled")
    return v if isinstance(v, bool) else None


def recipient_years(fm: dict, r: dict | None = None):
    """The fiscal years of a recipient entry's biennium: the one its OWN sections state
    (`biennium_fiscal_years` on the entry, oregon-budget#85 review finding 2), else -- a
    document written before the field -- the bill's. None when the entry's sections state no
    biennium."""
    if r is not None and "biennium_fiscal_years" in r:
        return r["biennium_fiscal_years"]
    return fm.get("biennium_fiscal_years")


def bill_bienniums(fm: dict) -> list:
    """Every biennium (as fiscal years) the bill's recipients are named for. A bill with no
    recipient entries has only its own `biennium_fiscal_years`."""
    recs = fm.get("appropriation_recipients") or []
    years = [recipient_years(fm, r) for r in recs]
    years = [y for y in years if y]
    return list(dict.fromkeys(tuple(y) for y in years)) or [fm.get("biennium_fiscal_years")]


def plan_joins(bills: list[dict], by_name: dict, mirror=None) -> dict:
    """Sort every appropriation into exactly one outcome. The one place that decides.

    A join is built ONLY for a bill with an Enrolled version (owner decision 2026-12-03,
    oregon-budget#84): "HB 2408 appropriates to X" beside real spending states a law the
    mirror gives no sign was passed. Order matters and is the point:

      out_of_range    no fiscal year of any biennium it names is in the mirror
      no_enrolled     a closed session, no Enrolled document on file -> no join
      unknown         no version list, or a session not confirmed closed -> no join
      unresolved      enrolled, but the agency does not resolve exactly
      joins           enrolled and resolved                         -> (fm, org) pairs

    UNKNOWN IS NOT "NO ENROLLED DOCUMENT ON FILE". Neither gets a join -- an honest none
    beats a wrong one, this repo's rule for anything it cannot establish -- but they are
    reported apart, because "a closed session's mirror has no Enrolled document" and "we have
    no usable record" must not be one state.

    A bill that names several recipients yields a join per registry body AND biennium it
    names, and one unresolved entry per recipient that does not resolve (see
    `plan_recipients`). The biennium is the one the recipient's own sections state, so a bill
    can be in range for one recipient and out of it for another.

    Enrollment is tested BEFORE the agency, so a bill that would be dropped either way is
    counted under the reason that does not depend on the registry. That keeps the unresolved
    lists (the agency-curation work) lists of bills that could actually be joined.
    """
    out = {"joins": [], "no_enrolled": [], "unknown": [], "unresolved": [],
           "out_of_range": []}
    for fm in bills:
        # A bill that states no biennium of its own (every section an amended earlier Act's)
        # is not "outside the mirror": no biennium was stated to be outside it. An Enrolled
        # one goes on to be reported as what it is (an accurate null: it only modifies prior
        # session laws); any other keeps the reason it always had.
        states_none = (not fm.get("appropriation_recipients")
                       and not fm.get("biennium_fiscal_years") and enrollment_of(fm) is True)
        if not states_none and all(biennium_coverage(y, mirror)[2] == "none"
                                   for y in bill_bienniums(fm)):
            out["out_of_range"].append(fm)
            continue
        state = enrollment_of(fm)
        if state is False:
            out["no_enrolled"].append(fm)
        elif state is None:
            out["unknown"].append(fm)
        else:
            joined, unresolved = plan_recipients(fm, by_name, mirror)
            out["joins"] += joined
            out["unresolved"] += unresolved
    return out


def plan_recipients(fm: dict, by_name: dict, mirror=None) -> tuple[list, list]:
    """(joins, unresolved) for ONE enrolled bill: a join per registry body and biennium it
    names.

    Each recipient in `appropriation_recipients` is resolved on its own; those that resolve to
    the same registry body (two spellings of one name) AND the same biennium share ONE join
    document, since a join is keyed on (bill, agency, biennium). A joins entry is
    `(view, org)` where `view` is the bill's frontmatter plus `_join_recipients`: only the
    recipient entries that resolved to that org in that biennium; `_biennium` (text, fiscal
    years) and `_plain_id` (the join keeps the unsuffixed id: it is the body's only biennium
    in the bill, or the bill's first one); `_unplaced`, the entries of the same body whose
    sections state no biennium (named, credited with no amount, never joined).

    An unresolved recipient is a view with `appropriated_to` set to the name the bill uses
    for it, so the report groups it as it always grouped a name, and `_joined_elsewhere`
    counting the joins the same bill did get.

    A document written before `appropriation_recipients` existed has one recipient, the
    `appropriated_to` it already had, and behaves exactly as it did; an entry written before
    `biennium_fiscal_years` takes the bill's.
    """
    recs = fm.get("appropriation_recipients")
    if recs is None:
        name = fm.get("appropriated_to") or ""
        org = resolve_agency(name, by_name)
        return ([(dict(fm, _join_recipients=[{"name": name, "sections": None,
                                              "stated_amounts": None,
                                              "shared_sections": []}]), org)]
                if org else []), ([] if org else [fm])
    if not recs:
        return [], [fm]
    by_org: dict[str, dict] = {}
    bad = []
    for r in recs:
        org = resolve_agency(r["name"], by_name)
        if not org:
            bad.append(r)
            continue
        e = by_org.setdefault(str(org["das_agency_number"]),
                              {"org": org, "groups": {}, "unplaced": []})
        years = recipient_years(fm, r)
        if years:
            e["groups"].setdefault(tuple(years), []).append(r)
        else:
            e["unplaced"].append(r)
    headline = tuple(fm.get("biennium_fiscal_years") or ())
    joined = []
    for e in by_org.values():
        for years, rs in e["groups"].items():
            if biennium_coverage(list(years), mirror)[2] == "none":
                continue                       # outside the mirror: nothing to join to
            text = rs[0].get("biennium") or fm.get("biennium")
            joined.append((dict(fm, appropriated_to=rs[0]["name"], _join_recipients=rs,
                                _biennium=(text, list(years)),
                                _plain_id=len(e["groups"]) == 1 or years == headline,
                                _unplaced=e["unplaced"],
                                _other_bienniums=[(g[0].get("biennium"), list(y))
                                                  for y, g in e["groups"].items()
                                                  if y != years]), e["org"]))
    # One unresolved row per NAME: a body named for two bienniums is one unresolved body.
    first_by_name: dict[str, dict] = {}
    for r in bad:
        first_by_name.setdefault(r["name"], r)
    bad = list(first_by_name.values())
    return joined, [dict(fm, appropriated_to=r["name"], _joined_elsewhere=len(joined))
                    for r in bad]


# A recipient named for two bienniums in one bill has a join for each: the bill's first keeps the
# plain id and the other carries its first fiscal year ("-fy2024").
JOIN_ID = re.compile(r"^join-\d{4}[a-z]\d+-[a-z]+\d+-agency-\d+(?:-fy\d{4})?$")
# A run that would retire more than this share of the joins on disk (and more than the
# floor) stops. Before #84 this generator retired ZERO joins in any run; #84 itself retired
# 388 of 648 (60%) on purpose. 10% is far above any registry or curation edit (a handful of
# bills) and far below a truncated or regressed sibling, which retires everything at once.
PRUNE_SHARE, PRUNE_FLOOR = 0.10, 5


class PruneRefused(Exception):
    """The run would delete an unusually large share of the existing joins."""


def is_generated_join(p: Path) -> bool:
    """A file this generator wrote: a join id as its name, the same id inside, and the keys
    only `build()` emits. Anything else in joins/ (a README, a hand-written note, a file that
    merely looks like a join) is not ours to delete."""
    if not JOIN_ID.match(p.stem):
        return False
    try:
        fm = yaml.safe_load(p.read_text().split("---\n", 2)[1])
    except (IndexError, yaml.YAMLError, UnicodeDecodeError):
        return False
    return (isinstance(fm, dict) and fm.get("id") == p.stem
            and "appropriation_document" in fm and "joins" in fm)


def prune_stale(out_dir: Path, keep: set[str], allow_large: bool = False) -> list[str]:
    """Delete the GENERATED join documents in `out_dir` whose id (file stem) is not in `keep`.

    The generator used to only ever WRITE, so a join it stopped producing stayed on disk and
    a hand `rm` was the only way to retire one -- and nothing stopped a later run recreating
    it. Now what is on disk is what a run produced. Two limits keep that from becoming the
    next hazard (oregon-budget#84 review A7):

      * only files `is_generated_join` accepts are ever deleted, never another .md;
      * retiring more than max(5, 10%) of the joins on disk raises PruneRefused BEFORE any
        deletion unless `allow_large` -- so re-running against a regressed sibling cannot
        silently wipe real joins and print an ordinary-looking count.
    """
    generated = [p for p in sorted(out_dir.glob("*.md")) if is_generated_join(p)]
    stale = [p for p in generated if p.stem not in keep]
    limit = max(PRUNE_FLOOR, int(PRUNE_SHARE * len(generated)))
    if len(stale) > limit and not allow_large:
        raise PruneRefused(
            f"would delete {len(stale)} of {len(generated)} existing join documents "
            f"(more than {limit}). That is not an ordinary run: check the sibling and the "
            f"bills/ `enrolled` values first. Nothing was deleted. Re-run with --allow-prune "
            f"if this retirement is intended.")
    for p in stale:
        p.unlink()
    return [p.name for p in stale]


def apply_joins(out_dir: Path, docs: dict[str, str], allow_large: bool = False) -> list[str]:
    """Retire the stale joins, THEN write `docs` ({id: text}). Refusal (PruneRefused) happens
    before anything is written, so a refused run leaves joins/ exactly as it was."""
    removed = prune_stale(out_dir, set(docs), allow_large)
    for doc_id, text in docs.items():
        (out_dir / f"{doc_id}.md").write_text(text)
    return removed


def spending(con, agency: str, years: list[int]) -> dict:
    ys = ", ".join(str(int(y)) for y in years)
    row = con.execute(
        f"select sum(expense), count(*), count(distinct vendor) from '{GLOB}' "
        f"where agency = ? and fiscal_year in ({ys})", [agency]).fetchone()
    per = con.execute(
        f"select fiscal_year, sum(expense) from '{GLOB}' where agency = ? "
        f"and fiscal_year in ({ys}) group by 1 order by 1", [agency]).fetchall()
    return {"total": row[0], "records": row[1], "vendors": row[2], "by_year": per}


def registry_match(name: str, org: dict) -> dict:
    """How the bill's own wording `name` reached registry row `org` (oregon-budget#86).

    Re-derives what `resolve_agency` already decided, so the document can say it: which
    registry field held the string ("oar_name", "alias" or "name"), the registry's own
    spelling of it, and whether the bill's wording equals it (ignoring case and apostrophe
    style) or differs only by the leading "Oregon"/"State" `resolve_agency` also tries.
    Describes the match and nothing else -- never that a body was renamed.
    """
    k = _norm(name or "")
    fields = ([("oar_name", org.get("oar_name"))]
              + [("alias", a) for a in org.get("aliases") or []]
              + [("name", org.get("name"))])
    for variant in (k, f"oregon {k}", k.removeprefix("oregon "), k.removeprefix("state ")):
        for matched_on, val in fields:
            if val and _norm(val) == variant:
                return {"matched_on": matched_on, "registry_string": val,
                        "exact": variant == k}
    return {"matched_on": None, "registry_string": None, "exact": False}


FIELD_WORDS = {"oar_name": "OAR name", "alias": "alias", "name": "name"}


def match_sentence(m: dict) -> str:
    """One sentence on why the registry row is the right one for the bill's wording."""
    if not m["matched_on"]:
        return "How the bill's wording matched the registry row is not recorded."
    if not m["exact"]:
        return (f"The bill's wording differs only by a leading \"Oregon\" or \"State\" from "
                f"the registry's {FIELD_WORDS[m['matched_on']]} \"{m['registry_string']}\" "
                f"for this body.")
    return {"oar_name": "The bill's wording is the registry's OAR name for this body.",
            "alias": f"The registry lists \"{m['registry_string']}\" as an alias of this body.",
            "name": f"The registry's name for this body is \"{m['registry_string']}\", "
                    f"the bill's wording."}[m["matched_on"]]


def stated_for_recipients(recs: list[dict], bill_id: str, unplaced=()) -> list[str]:
    """What the bill states for the recipient(s) of one join, as prose lines (#85).

    Only figures the bill's own sections state for THIS recipient alone. A section that names
    more than one recipient is never split between them, and a recipient with no stated total
    says so; an allocation the bill does not state is not invented here. `unplaced` are the
    entries of the same body whose sections state no biennium: named here, credited with no
    amount, because a figure with no stated biennium cannot be set under one.
    """
    out = []
    for r in recs:
        if r.get("sections") is None:
            continue                       # a document from before the field: no figures
        secs = ", ".join(r["sections"])
        label = f"Section{'s' if len(r['sections']) > 1 else ''} {secs} (\"{r['name']}\")"
        if r.get("stated_amounts"):
            amts = " and ".join(f"${a:,}" for a in r["stated_amounts"])
            out.append(f"- {label}: the bill states {amts} for this recipient alone.")
        if r.get("shared_sections"):
            shared = ", ".join(r["shared_sections"])
            out.append(f"- Section{'s' if len(r['shared_sections']) > 1 else ''} {shared} "
                       f"names more than one recipient, and the parsed text does not divide "
                       f"its amounts between them, so this document attributes no amount "
                       f"from {'those sections' if len(r['shared_sections']) > 1 else 'that section'} "
                       f"to this recipient.")
        if not r.get("stated_amounts") and not r.get("shared_sections"):
            out.append(f"- {label}: the bill states no total amount for this recipient in "
                       f"the sections that name it (it may itemize; see `{bill_id}`).")
    for r in unplaced:
        out.append(f"- Section{'s' if len(r['sections']) > 1 else ''} "
                   f"{', '.join(r['sections'])} name{'' if len(r['sections']) > 1 else 's'} "
                   f"this recipient but state no biennium, so no amount from "
                   f"{'them' if len(r['sections']) > 1 else 'it'} is printed here.")
    return out


def build(fm: dict, org: dict, con, today: str, cw: dict,
          mirror=None, in_progress=None) -> tuple[str, str]:
    code = org["das_agency_number"]
    basis, basis_key = basis_provenance(code, cw)
    # The biennium of THIS join: the one its recipient's own sections state (`_biennium`, set
    # by plan_recipients), else the bill's -- a view built without plan_recipients.
    bien_text, bfys_ = fm.get("_biennium") or (fm.get("biennium"), fm["biennium_fiscal_years"])
    bfys = list(bfys_)
    years, not_mirrored, coverage = biennium_coverage(bfys, mirror)
    if coverage == "none":
        raise ValueError(f"{fm['id']}: no fiscal year of its biennium "
                         f"{bfys} is in the mirror; nothing to join")
    partial = coverage == "partial"
    # Of the years the mirror does not count, the ones it holds PART of (oregon-budget#87).
    in_prog = sorted(y for y in not_mirrored
                     if y in (MIRROR_IN_PROGRESS if in_progress is None else in_progress))
    # The recipient(s) the bill itself names that resolved to this body; a document built
    # without plan_recipients (a test, an older caller) has the one `appropriated_to`.
    recipients = fm.get("_join_recipients") or [
        {"name": fm.get("appropriated_to") or org["name"], "sections": None,
         "stated_amounts": None, "shared_sections": []}]
    bspan = fy_span(bfys)                             # the whole biennium
    cspan = fy_span(years)                            # the part the mirror holds
    sp = spending(con, code, years)
    doc_id = f"join-{fm['id'].replace('appropriations-', '')}-agency-{code}"
    if not fm.get("_plain_id", True):
        doc_id += f"-fy{bfys[0]}"

    # The join entries. Every one is checked by --check: the document must exist here,
    # and the {dataset, key} must return rows from the mirror.
    # Only for a year in which the agency recorded spending: there is no agency-year
    # document, and the key selects no rows, for a year with none (agency 258 has no FY2022
    # row, and HB 5202 (2022R1) is a 258 join over FY2022-23). `fiscal_years` keeps every
    # year of the MIRROR the biennium covers, and the text names the empty ones.
    years_with_rows = [y for y, _ in sp["by_year"]]
    years_without = [y for y in years if y not in years_with_rows]
    joins = [{"document_id": f"expenditures-{code}-fy{y}", "dataset": "expenditures",
              "key": f"agency={code};fiscal_year={y}"} for y in years_with_rows]

    out_fm = {
        "schema_version": 1, "corpus": "oregon-budget", "jurisdiction": "oregon",
        "id": doc_id,
        "title": (f"{fm['citation']} → agency {code} spending, {cspan} only "
                  f"(partial biennium {bspan})" if partial else
                  f"{fm['citation']} → agency {code} spending, {cspan}"),
        "doc_type": "dataset_doc",
        "citation": f"Join: {fm['citation']} to Oregon Agency Expenditures agency {code}",
        "issuing_body": "Oregon Department of Administrative Services",
        "source_url": fm["source_url"],
        "source_format": "soda",
        "snapshot_policy": "hash-only",
        "status": "current",
        "content_mode": "summary",
        "last_verified": "",  # rule 6: only corpus-verify writes this
        "verified_by": "",
        "maintainer": MAINTAINER,
        "human_reviewed": False,
        "joins": joins,
        "relationships": {"implements": [], "implemented_by": [],
                          "references_external": [fm["citation"]],
                          "related": [fm["id"]] + [j["document_id"] for j in joins],
                          "supersedes": []},
        "tags": ["oregon-budget", "join", f"agency-{code}", "unreviewed"],
        "appropriation_document": fm["id"],
        "sibling_corpus": fm.get("sibling_corpus"),
        "sibling_document_id": fm.get("sibling_document_id"),
        "agency_code": code,
        "agency_registry_slug": org["slug"],
        # WHY that slug is right, carried from the crosswalk rather than restated, so a
        # consumer reading this document can tell a mechanical match from a judgment. It
        # is the crosswalk's warrant for the AGENCY, about the crosswalk key named below
        # — not a description of how this bill's own `appropriated_to` string matched.
        "agency_registry_basis": basis,
        "agency_registry_basis_key": basis_key,
        "agency_registry_corpus": "executive-regulatory-frameworks",
        # The registry's name for the body, kept apart from the bill's own wording
        # (`bill_recipients[].name`) -- the two are different facts (oregon-budget#86).
        "agency_registry_name": org["name"],
        "bill_recipient_count": len({r["name"] for r in fm.get("appropriation_recipients") or []})
                                or len(recipients),
        "bill_recipients": [dict(r, registry_match=registry_match(r["name"], org))
                            for r in recipients],
        "biennium": bien_text,
        "fiscal_years": years,
        # PARTIAL BIENNIUM, machine-readable. Present ONLY when the mirror holds some but
        # not all of the appropriation's fiscal years, so a join over a full biennium is
        # byte-for-byte what it was before this field existed; absence means complete.
        # A tool that sets the appropriation against `fiscal_years` spending must read
        # `biennium_coverage` first -- see the banner and "At a glance" in the body.
        **({"biennium_coverage": "partial",
            "biennium_fiscal_years": bfys,
            "fiscal_years_not_mirrored": not_mirrored,
            **({"fiscal_years_in_progress": in_prog} if in_prog else {})}
           if partial else {}),
        # The mapping that makes this join possible, recorded ON the join rather than
        # applied silently. A reader who rejects it can discard this document.
        "biennium_to_fiscal_year_assumption": (
            "Oregon's fiscal year runs 1 July to 30 June and is named for the calendar "
            "year it ends in, so a biennium ending 30 June 2025 covers FY2024 and FY2025. "
            "This is a stated convention, not something the expenditure dataset asserts "
            "about itself."),
    }

    L = []
    L.append(f"> **{DISCLAIMER} — UNREVIEWED.** This document links an appropriation to an")
    L.append("> agency's spending records. The spending figures **do not account for** the")
    L.append("> appropriation — see below. Neither side has been checked by a person.")
    if partial:
        L.append("")
        absent = [y for y in not_mirrored if y not in in_prog]
        held = (f"The spending mirror holds {cspan}"
                + (f", has only part of {fy_span(in_prog)} (a year IN PROGRESS, not counted "
                   f"here)" if in_prog else "")
                + (f" and holds nothing for {fy_span(absent)}" if absent else ""))
        L.append(f"> **PARTIAL BIENNIUM — {cspan} ONLY.** The appropriation is for the "
                 f"biennium {bspan}. {held}, so every spending figure below covers "
                 f"part of the biennium. It is not a full-biennium total, and it must not "
                 f"be set against the appropriation as a share or a percentage spent.")
    L.append("")
    L.append(f"# {fm['citation']} → agency {code}")
    L.append("")
    L.append("## At a glance")
    L.append("")
    wording = " and ".join(f"**{r['name']}**" for r in recipients)
    L.append(f"{fm['citation']} appropriates to {wording}, the recipient as the bill words "
             f"it, for the **biennium {bien_text}**, which on the stated "
             f"fiscal-year convention covers **{bspan}**.")
    others = fm.get("_other_bienniums") or []
    if others:
        L.append("")
        L.append("The bill's sections also name this recipient for "
                 + ("another biennium: " if len(others) == 1 else "other bienniums: ")
                 + "; ".join(f"{b} ({fy_span(y)})" for b, y in others)
                 + ". Each biennium has its own join document, and no figure from one is "
                   "printed under another.")
    L.append("")
    L.append(f"The registry body this resolved to is **{org['name']}** (budget agency code "
             f"`{code}`, registry slug `{org['slug']}`). "
             + " ".join(match_sentence(registry_match(r["name"], org)) for r in recipients))
    L.append("")
    every = fm.get("appropriation_recipients") or []
    names = list(dict.fromkeys(r["name"] for r in every))
    if len(names) > 1:
        # NOT "the bill names N recipients in all": only the sections that read "there is
        # appropriated to <body>" are read (oregon-budget#85 review, finding 4).
        L.append(f"Read as \"there is appropriated to <body>\" sentences, the bill's sections "
                 f"name {len(names)} recipients: "
                 + "; ".join(f"{n} (section"
                             f"{'s' if len({x for r in every if r['name'] == n for x in r['sections']}) > 1 else ''} "
                             f"{', '.join(dict.fromkeys(x for r in every if r['name'] == n for x in r['sections']))})"
                             for n in names)
                 + ". Each one that resolves to a registry body has its own join document; "
                   "those that do not are listed in `_meta/unresolved-agencies.md`.")
        L.append("")
    if fm.get("adjustment_sections"):
        n = fm["adjustment_sections"]
        L.append(f"The bill also has {n} section{'s' if n > 1 else ''} that raise"
                 f"{'' if n > 1 else 's'} or lower"
                 f"{'' if n > 1 else 's'} an earlier appropriation or limitation (\"is increased "
                 f"by\", \"is decreased by\"). Those forms are not read, so this document "
                 f"says nothing about them: a body the bill names only that way has no join "
                 f"here, and one it names both ways has the amounts of the appropriation "
                 f"sections only (`_meta/unresolved-agencies.md`, section 5).")
        L.append("")
    if partial:
        L.append(f"**The spending mirror holds {cspan} only** — {len(years)} of the "
                 f"biennium's {len(fm['biennium_fiscal_years'])} fiscal years. "
                 + (f"{fy_span(not_mirrored)} is not counted: the mirror holds only part of "
                    f"{fy_span(in_prog)}, a year in progress." if in_prog and
                    set(in_prog) == set(not_mirrored)
                    else f"{fy_span(not_mirrored)} is not in the mirror."
                    + (f" (Part of {fy_span(in_prog)}, a year in progress, is held but not "
                       f"counted.)" if in_prog else "")))
        L.append("")
    scope = f"In {cspan}" if partial else "In those fiscal years"
    if sp["total"] is not None:
        L.append(f"{scope} that agency recorded **${sp['total']:,}** of "
                 f"spending across {sp['records']:,} transactions and "
                 f"{sp['vendors']:,} distinct payees."
                 + (f" This is {cspan} alone, not the biennium." if partial else ""))
        if years_without:
            L.append("")
            L.append(f"The mirror holds **no spending** for agency {code} in "
                     f"{fy_span(years_without) if len(years_without) > 1 else 'FY' + str(years_without[0])}"
                     f" (a covered year with no rows, so there is no agency-year document "
                     f"for it). That is a finding, not an error.")
    else:
        L.append(f"The mirror holds **no spending at all** for agency {code} in "
                 f"{cspan}. That is a finding, not an error: it means "
                 f"this agency recorded no expenditures in {'that year' if len(years) == 1 else 'those years'}.")
    L.append("")
    stated = stated_for_recipients(recipients, fm["id"], fm.get("_unplaced") or [])
    if stated:
        L.append("## What the bill states for this recipient")
        L.append("")
        L.append(f"Read out of the bill's sections by a parser (`{fm['id']}`, not "
                 f"human-reviewed). These are appropriation figures, not spending, and they "
                 f"are not set against the spending below. Only sections that appropriate are "
                 f"read: a section that opens \"... is amended to read\" restates an earlier "
                 f"Act's appropriation, and an expenditure limitation (\"the maximum limit for "
                 f"payment of expenses\") appropriates nothing; neither is counted here.")
        L.append("")
        L += stated
        L.append("")
    L.append("## What this join does and does not say")
    L.append("")
    L.append("**It links an entity and a period, not dollars.** The appropriation was made "
             "to this agency for a purpose stated in the bill. The figure above is that "
             "agency's *total* recorded spending from *every* funding source, at "
             "vendor-transaction grain. It is not the appropriation being spent, it is "
             "not a superset of it in any traceable way, and the two numbers must not be "
             "compared as though one accounts for the other.")
    L.append("")
    if partial:
        L.append(f"**It also covers only part of the biennium.** The appropriation spans "
                 f"{bspan}; the spending shown is {cspan}. Even setting aside that the "
                 f"agency's total is not the appropriation, the two do not cover the same "
                 f"period, so no ratio of one to the other is offered anywhere in this "
                 f"document and none should be derived from it.")
        L.append("")
    L.append("Answering \"was this appropriation spent?\" needs an expenditure record "
             "carrying the appropriation's own identifier. This dataset has no such "
             "column, so that question cannot be answered from this corpus, and this "
             "document does not pretend otherwise.")
    L.append("")
    if sp["by_year"]:
        L.append("## Agency spending by fiscal year")
        L.append("")
        L.append("| Fiscal year | Recorded spending |")
        L.append("|---|---:|")
        for y, amt in sp["by_year"]:
            L.append(f"| FY{y} | ${amt:,} |")
        L.append("")
    L.append("## Provenance")
    L.append("")
    L.append(f"- Appropriation figures: `{fm['id']}` in this corpus — machine-extracted "
             f"from bill text and **not human-reviewed**.")
    L.append(f"- Bill text: `{fm.get('sibling_document_id')}` in the "
             f"`{fm.get('sibling_corpus')}` corpus, referenced not copied.")
    L.append(f"- Agency identity: `{org['slug']}` in the "
             f"`executive-regulatory-frameworks` corpus, whose registry carries the "
             f"hand-reviewed `das_agency_number: {code}`. Resolved here by matching the "
             f"bill's own wording of the recipient against that registry, exact-only "
             f"(see the match sentence under At a glance).")
    L.append(f"- Agency identity, independently: `_meta/agency-crosswalk.yml` resolves the "
             f"expenditure feed's own name for this body, `{basis_key}`, to the same slug "
             f"on basis `{basis}`. The `agency_registry_basis` in this document's "
             f"frontmatter is THAT claim, about THAT string — not a description of how the "
             f"bill's wording matched.")
    L.append(f"- Spending: the committed Parquet mirror, reconciled against live SODA "
             f"weekly.")
    L.append("")
    return doc_id, f"---\n{yaml.safe_dump(out_fm, sort_keys=False, allow_unicode=True, width=100)}---\n\n" + "\n".join(L)


def _is_int_list(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, int) and not isinstance(x, bool)
                                       for x in v)


def _bare(r: dict) -> dict:
    """A bill_recipients entry as the BILL has it: without the join's `registry_match`."""
    return {k: v for k, v in r.items() if k != "registry_match"}


def join_bill_years(bill: dict, fm: dict):
    """The fiscal years of the biennium this join is for, taken from the BILL's recipient
    entries the join cites (never from what the join says about itself). Falls back to the
    bill's own years for a join with no recipient entries (a document from before #85)."""
    by_key = {(e.get("name"), tuple(e.get("sections") or ())): e
              for e in bill.get("appropriation_recipients") or []}
    years = []
    for r in fm.get("bill_recipients") or []:
        e = by_key.get((r.get("name"), tuple(r.get("sections") or ())))
        if e is not None and "biennium_fiscal_years" in e:
            years.append(e["biennium_fiscal_years"])
    return years[0] if years else bill.get("biennium_fiscal_years")


def check_recipients(p: Path, fm: dict) -> int:
    """Every recipient entry a join carries must be one the bill's own document has, figures
    and biennium included (oregon-budget#85 review, findings 1-3).

    A join states that the named bill appropriated those amounts to that recipient for that
    biennium. The bill document is where an expenditure limitation, an amending section and a
    section's own biennium were decided, so a join whose entry differs from the bill's -- an
    amount a limitation supplied, a figure of another biennium -- fails here instead of being
    believed. A join with no `bill_recipients` (written before #85) has nothing to compare."""
    bill_path = BILLS / f"{fm.get('appropriation_document')}.md"
    if not bill_path.is_file() or not fm.get("bill_recipients"):
        return 0
    bill = yaml.safe_load(bill_path.read_text().split("---\n", 2)[1])
    have = [e for e in bill.get("appropriation_recipients") or []]
    bad = 0
    for r in fm["bill_recipients"]:
        if r.get("sections") is None:
            continue                        # a legacy entry: the bare `appropriated_to`
        if _bare(r) not in have:
            print(f"  FAIL {p.name}: recipient entry {r.get('name')!r} (sections "
                  f"{r.get('sections')}, amounts {r.get('stated_amounts')}, biennium "
                  f"{r.get('biennium')!r}) is not in {fm['appropriation_document']}'s "
                  f"appropriation_recipients")
            bad += 1
    return bad


def check_coverage(p: Path, fm: dict, mirror, in_progress=None) -> int:
    """Problems with one join's statement of how much of its biennium it covers.

    A join over part of a biennium must be marked partial, name the years it lacks, and say
    so in its text; a join over all of it must not claim otherwise. Derived from the BILL's
    own fiscal years and the manifest, never from what the join says about itself -- a
    document that dropped its marker would otherwise vouch for itself.
    """
    bill_path = BILLS / f"{fm.get('appropriation_document')}.md"
    if not bill_path.is_file():
        return 0                      # the dangling reference is reported by the caller
    bill = yaml.safe_load(bill_path.read_text().split("---\n", 2)[1])
    bill_years = join_bill_years(bill, fm)
    covered, missing, kind = biennium_coverage(bill_years, mirror)
    in_prog = sorted(y for y in missing
                     if y in (MIRROR_IN_PROGRESS if in_progress is None else in_progress))
    bad = 0
    # The coverage fields are typed HERE: `extra_schema_checks` cannot do it (it parses the
    # whole .md as YAML, and a frontmatter document is not one). A string "2026" in
    # `biennium_fiscal_years` would otherwise slip past every comparison below.
    for key in ("fiscal_years", "biennium_fiscal_years", "fiscal_years_not_mirrored",
                "fiscal_years_in_progress"):
        if key in fm and not _is_int_list(fm[key]):
            print(f"  FAIL {p.name}: {key} must be a list of integers, got {fm[key]!r}")
            bad += 1
    if "biennium_coverage" in fm and fm["biennium_coverage"] != "partial":
        print(f"  FAIL {p.name}: biennium_coverage must be 'partial' or absent, got "
              f"{fm['biennium_coverage']!r}")
        bad += 1
    if list(fm.get("fiscal_years_in_progress") or []) != (in_prog if kind == "partial" else []):
        print(f"  FAIL {p.name}: fiscal_years_in_progress {fm.get('fiscal_years_in_progress')} "
              f"is not the year(s) the manifest holds only part of ({in_prog}) -- a join "
              f"must say a missing year is in progress, and only when it is")
        bad += 1
    if list(fm.get("fiscal_years") or []) != covered:
        print(f"  FAIL {p.name}: fiscal_years {fm.get('fiscal_years')} is not the part of "
              f"its biennium the mirror holds ({covered})")
        bad += 1
    if kind == "partial":
        if (fm.get("biennium_coverage") != "partial"
                or list(fm.get("fiscal_years_not_mirrored") or []) != missing
                or list(fm.get("biennium_fiscal_years") or []) != list(bill_years)
                or "PARTIAL BIENNIUM" not in p.read_text()):
            print(f"  FAIL {p.name}: covers {covered} of {bill_years} "
                  f"but does not say so (needs biennium_coverage: partial, "
                  f"biennium_fiscal_years, fiscal_years_not_mirrored: {missing}, and the "
                  f"PARTIAL BIENNIUM banner)")
            bad += 1
    elif fm.get("biennium_coverage") or fm.get("fiscal_years_not_mirrored"):
        print(f"  FAIL {p.name}: marked partial but its whole biennium is in the mirror")
        bad += 1
    return bad


def check_enrolled(p: Path, fm: dict) -> int:
    """A join must rest on a bill with an Enrolled document on file (oregon-budget#84).

    Read from the BILL's own `enrolled`, never from what the join says about itself. A join
    on a bill with no Enrolled document on file, or on one whose enrollment is unknown, is a
    failure: it states "appropriates" for a bill the mirror gives no sign was passed. (That the bill's `enrolled`
    matches the sibling is `extract_appropriations.py --check --sibling`'s claim.)"""
    bill_path = BILLS / f"{fm.get('appropriation_document')}.md"
    if not bill_path.is_file():
        return 0                      # the dangling reference is reported by the caller
    bill = yaml.safe_load(bill_path.read_text().split("---\n", 2)[1])
    state = enrollment_of(bill)
    if state is True:
        return 0
    print(f"  FAIL {p.name}: its bill {fm['appropriation_document']} is "
          + ("without an Enrolled document on file (documents on file: "
             f"{bill.get('bill_text_versions_available')}); no join may rest on it"
             if state is False else
             "of unknown enrollment (no `enrolled` recorded); no join may rest on it"))
    return 1


def check(con) -> int:
    """Referential integrity for every `joins:` block. The gate the toolkit does not have."""
    docs = {p.stem for root in ("expenditures", "bills", "datasets", "joins")
            for p in (ROOT / root).glob("*.md")}
    files = sorted(OUT.glob("*.md"))
    if not files:
        print("no join documents", file=sys.stderr)
        return 1
    bad = entries = 0
    mirror, in_progress = mirrored_years(), in_progress_years()
    for p in files:
        fm = yaml.safe_load(p.read_text().split("---\n", 2)[1])
        for j in fm.get("joins") or []:
            entries += 1
            if j["document_id"] not in docs:
                print(f"  FAIL {p.name}: document_id {j['document_id']!r} resolves nowhere")
                bad += 1
                continue
            # The key must actually select rows. A key matching nothing is a join that
            # looks real and answers nothing.
            kv = dict(part.split("=", 1) for part in j["key"].split(";"))
            n = con.execute(
                f"select count(*) from '{GLOB}' where agency = ? and fiscal_year = ?",
                [kv["agency"], int(kv["fiscal_year"])]).fetchone()[0]
            if n == 0:
                print(f"  FAIL {p.name}: key {j['key']!r} matches no rows in the mirror")
                bad += 1
        for ref in ("appropriation_document",):
            if fm.get(ref) and fm[ref] not in docs:
                print(f"  FAIL {p.name}: {ref} {fm[ref]!r} resolves nowhere")
                bad += 1
        bad += check_coverage(p, fm, mirror, in_progress)
        bad += check_recipients(p, fm)
        bad += check_enrolled(p, fm)
    print(f"\n{len(files)} join document(s), {entries} join entries checked")
    print("every document_id resolves and every key matches rows" if not bad
          else f"  {bad} problem(s)")
    return 1 if bad else 0



# ONE reader and ONE lookup for the crosswalk, imported rather than reimplemented.
# Written the other way first, and the two copies immediately disagreed: this file's
# lookup rescanned the mapping linearly and could not see the das-number conflict that
# --check fails on, so a rebuild could write a basis the gate then rejected.
import link_agency_registry as registry_link                     # noqa: E402
import extract_appropriations as bill_wording                   # noqa: E402

CROSSWALK = registry_link.CROSSWALK


def load_crosswalk(path: Path = CROSSWALK) -> dict:
    """The crosswalk, or {} when it is absent. Absence is the caller's decision to make:
    --unresolved-report degrades to "not recorded", the builder refuses to run."""
    return registry_link.load_crosswalk(path) if path.is_file() else {}


def basis_provenance(code: str, cw: dict) -> tuple[str, str]:
    """(basis, crosswalk key) for DAS agency number `code`.

    TWO DIFFERENT RESOLUTIONS OF THE SAME BODY MEET IN A JOIN DOCUMENT, and conflating
    them would misattribute a warrant. This document's `agency_registry_slug` was reached
    by resolve_agency() matching the BILL's `appropriated_to` string ("Department of
    Justice") against the registry. The crosswalk reached the same slug from the
    EXPENDITURE feed's string ("JUSTICE, DEPT OF") through the DAS number. They agree —
    --check fails if they ever do not — but the `basis` recorded here is the crosswalk's,
    about the crosswalk's key, and stamping it unlabelled would read as a description of
    how the bill's own string matched. So the key travels with the basis and a reader can
    see which string it is a claim about.

    Raises rather than defaulting: a join that asserts a registry identity with no
    recorded basis is exactly the state oregon-budget#23 was filed on, and a blank there
    would be indistinguishable from a mapping nobody recorded.
    """
    index, conflicts = registry_link.by_das_number(cw.get("mapping") or {})
    if conflicts:
        raise KeyError("; ".join(conflicts))
    for key, entry in sorted((cw.get("mapping") or {}).items()):
        if str(entry.get("das_agency_number") or "") == str(code):
            return index[str(code)]["basis"], key
    raise KeyError(f"_meta/agency-crosswalk.yml maps no agency with das_agency_number "
                   f"{code!r}; the join cannot record why its slug is right")


def crosswalk_decision(name: str, cw: dict) -> str:
    """The decision recorded for `name` in _meta/agency-crosswalk.yml, for section 4.

    THE CROSSWALK IS THE SOURCE OF RECORD for why a body has no registry counterpart;
    this report renders it. Before that was decided (oregon-budget#23) the reason lived
    only in this generator's section-4 paragraph, which is a fixed class statement printed
    over whichever names scored below the fuzzy threshold — a bucket label being read as a
    finding about each body in it. A body with no entry reads as "not recorded" rather
    than as a blank cell, because a blank is precisely how "we looked and there is nothing"
    and "nobody has looked" became the same state.
    """
    entry = (cw.get("unmapped") or {}).get(name) or (cw.get("mapping") or {}).get(name)
    if not isinstance(entry, dict):
        return "**not recorded** — add an entry to `_meta/agency-crosswalk.yml`"
    if entry.get("slug"):
        return f"mapped to `{entry['slug']}` (basis `{entry.get('basis')}`)"
    reason = " ".join((entry.get("reason") or "").split())
    return f"`{entry.get('basis')}` — {reason}"


def unresolved_report(registry: Path) -> int:
    """Write the unresolved-agency work list.

    GENERATED, not hand-maintained, so it cannot quietly go stale as the extractor improves
    or the sibling registry gains codes. Regenerate with:

        python3 src/build_joins.py --unresolved-report

    The categories matter more than the count. Most of this list is NOT a missing registry
    mapping — it is the extractor failing to capture a name — and reporting one as the
    other would send someone to curate data that is already there.
    """
    import collections
    import re
    from datetime import datetime, timezone

    by_name = load_registry_or_refuse(registry)
    if by_name is None:
        return 2
    reg = yaml.safe_load(registry.read_text())["organizations"]

    STOP = {"of", "the", "and", "state", "oregon", "department", "office", "commission",
            "board", "division"}

    def toks(t):
        return {w for w in re.sub(r"[^a-z ]", " ", t.lower()).split() if w not in STOP}

    def suggest(name):
        """Closest registry entry by content-word overlap. A SUGGESTION for a human, never
        applied — this is exactly the fuzzy matching resolve_agency refuses to do.

        Scored against every string the registry records for a body -- `oar_name`, each
        alias and `name` -- because those are what the registry's own row says about it. It
        used to score `oar_name` alone, and a body whose bill wording equals a row's
        statutory `name` exactly (Oregon Board of Psychology: oar_name "Mental Health
        Regulatory Agency, Oregon Board of Psychology") scored 0.43 and was filed under "No
        registry counterpart", although the registry has it. Row-level: the best score of
        any of its strings."""
        t = toks(name)
        if not t:
            return None, 0.0
        best, score = None, 0.0
        for o in reg:
            for text in [o.get("oar_name"), o.get("name"), *(o.get("aliases") or [])]:
                ot = toks(text or "")
                if not ot:
                    continue
                j = len(t & ot) / len(t | ot)
                if j > score:
                    best, score = o, j
        return best, score

    plan = plan_joins(load_bills(), by_name)
    groups = collections.defaultdict(list)
    for fm in plan["unresolved"]:
        groups[(fm.get("appropriated_to") or "").strip()].append(fm)

    blank, modifies, multi, missing, variant, nocode, absent = [], [], [], [], [], [], []
    for name, docs in groups.items():
        if not name or len(toks(name)) == 0:
            # The bill itself leaves the recipient blank ("appropriated to ______") — a
            # budget-bill template with the agency not filled in. Separated from a real
            # extraction failure because they need opposite responses: nothing can fix a
            # name the bill does not contain.
            # Partition PER DOCUMENT, not per group. The empty-name group mixes both
            # cases, and an `all()` over the group put every one of them in whichever
            # bucket the outlier chose.
            b = [d for d in docs if d.get("blank_recipient")]
            rest = [d for d in docs if not d.get("blank_recipient")]
            # A null that is ACCURATE is not a parser failure. Two shapes, both flagged
            # by the extractor itself: bills that only modify/amend prior session laws
            # (the recipient lives in the amended chapter), and multi-recipient
            # itemizations (a single field cannot carry several recipients without
            # attributing the whole bill to one of them).
            mod = [d for d in rest if d.get("modifies_prior_appropriations")
                   or d.get("amends_prior_law")]
            mr = [d for d in rest
                  if d.get("recipients_in_itemization") and d not in mod]
            m = [d for d in rest if d not in mod and d not in mr]
            if b:
                blank.append((name, b, None, 0.0))
            if mod:
                modifies.append((name, mod, None, 0.0))
            if mr:
                multi.append((name, mr, None, 0.0))
            if m:
                missing.append((name, m, None, 0.0))
            continue
        best, score = suggest(name)
        if best and best.get("das_agency_number") and score >= 0.6:
            variant.append((name, docs, best, score))
        elif best and score >= 0.6:
            # The body IS in the registry — it simply carries no das_agency_number,
            # because it has no separately-recorded spending line. Reporting it as "no
            # registry counterpart" would send someone to create an entry that exists.
            nocode.append((name, docs, best, score))
        else:
            absent.append((name, docs, best, score))

    n = sum(len(d) for d in groups.values())
    also = sum(1 for d in groups.values() for f in d if f.get("_joined_elsewhere"))
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    L = [f"# Unresolved agencies", "",
         f"_Generated {today} by `python3 src/build_joins.py --unresolved-report`. "
         f"Do not edit by hand._", "",
         f"**{n} appropriations** across **{len(groups)} distinct names** "
         f"come from bills that overlap the "
         f"{mirror_span()} expenditure mirror (wholly or in part — a biennium the mirror "
         f"holds only one fiscal year of counts) and have an Enrolled document on file, but "
         f"name a recipient that does not resolve against the sibling registry's "
         f"`das_agency_number`, so no join was built for that recipient. A bill that "
         f"names several recipients (oregon-budget#85) is counted once for each one that "
         f"does not resolve, and still has a join for each one that does: "
         f"{also} of these are on a bill that was joined to other recipients. "
         f"Sections 1-4 below list ONLY such bills and recipients; a bill with no Enrolled document on "
         f"file is listed in section 0 and never here, because no agency mapping would "
         f"give it a join.", "",
         "Resolution is deliberately exact-only. A near-match attaches an appropriation to "
         "the wrong agency and the result reads as a finding — which is how the "
         "*Legislative* Revenue Office once got matched to the Department of Revenue. "
         "Everything below stays unjoined until a human confirms it.", ""]

    def by_session(fms):
        c = collections.Counter(f["id"].split("-")[1] for f in fms)
        return ", ".join(f"{k.upper()} {v}" for k, v in sorted(c.items()))

    def id_table(fms, reason=False):
        # `resolves in registry` is what lets link_agency_registry.py --check accept a
        # crosswalk reason about a body named here: only a `no` row is a body with no
        # registry counterpart, the claim those reasons make.
        rows = ["| appropriation document | recipient the bill names | documents on file "
                "| resolves in registry |" + (" reason |" if reason else ""),
                "|---|---|---|---|" + ("---|" if reason else "")]
        for f in sorted(fms, key=lambda f: f["id"]):
            vers = ", ".join(f.get("bill_text_versions_available") or []) or "none"
            name = (f.get("appropriated_to") or "").strip()
            res = "—" if not name else ("yes" if resolve_agency(name, by_name) else "no")
            why = (f" {f.get('enrollment_unknown_reason') or bill_wording.UNKNOWN_NO_LIST} |"
                   if reason else "")
            rows.append(f"| `{f['id']}` | {name or '—'} | {vers} | {res} |{why}")
        return rows

    ne, unk = plan["no_enrolled"], plan["unknown"]
    L += ["## 0. No Enrolled document on file — no join, by decision", "",
          f"**{len(ne)} appropriations.** Reason: **no Enrolled document on file**. "
          f"{bill_wording.NO_ENROLLED_FACT} {bill_wording.MIRROR_SCOPE}, so this section "
          f"does not say how far any of these bills got, only that no Enrolled document is "
          f"on file for it. {bill_wording.ENROLLED_MEANS} A join stating that a bill "
          f"\"appropriates\" to an agency, beside the agency's real spending, would state "
          f"something the mirror gives no sign of (owner decision, oregon-budget#84). Each "
          f"bill's appropriation document stays in `bills/`, says so at the top, and "
          f"carries `enrolled: false`. Only sessions listed in `_meta/closed-sessions.yml` "
          f"are counted here. By session: {by_session(ne) or 'none'}. Counted over the "
          f"bills whose biennium overlaps the {mirror_span()} mirror; a bill with no "
          f"resolvable agency is listed here too, under the one reason that does not "
          f"depend on the registry.", ""]
    L += id_table(ne) if ne else ["_None._"]
    L += ["", "## 0b. Enrollment not known — no join", "",
          f"**{len(unk)} appropriation{'s' if len(unk) != 1 else ''}.** The bill's document "
          f"records `enrolled: null` and a reason: either the sibling gave no list of "
          f"documents on file for it (`no version list`), or its session is not listed in "
          f"`_meta/closed-sessions.yml` (`session not confirmed closed`), where an absent "
          f"Enrolled document shows nothing yet. That is **not** the same as no Enrolled "
          f"document on file. No join is built (an honest none beats a wrong one), and it "
          f"is counted apart.", ""]
    L += id_table(unk, reason=True) if unk else ["_None._"]
    L += [""]

    L += ["## 1. The BILL leaves the recipient blank — nothing to fix", "",
          f"**{sum(len(d) for _, d, _, _ in blank)} appropriations.** The text reads "
          f"`appropriated to ______`. These are HB 5000-series budget templates whose "
          f"agency has not been filled in yet, so no agency could be extracted because "
          f"**the bill names none**. Not a parser defect and not a registry gap — there is "
          f"no fix, only accurate reporting.", "",
          "| captured value | appropriations | example bill |", "|---|---:|---|"]
    for name, docs, _, _ in sorted(blank, key=lambda x: -len(x[1])):
        L.append(f"| `{name or '(empty)'}` | {len(docs)} | `{docs[0]['id']}` |")

    L += ["", "## 1b. Extraction genuinely failed — the parser", "",
          f"**{sum(len(d) for _, d, _, _ in missing)} appropriations.** The bill names an "
          f"agency and `APPROPRIATED_TO` failed to capture it. This is parser work in "
          f"`src/extract_appropriations.py`.", ""]
    if missing:
        L += ["| captured value | appropriations | example bill |", "|---|---:|---|"]
        for name, docs, _, _ in sorted(missing, key=lambda x: -len(x[1])):
            L.append(f"| `{name or '(empty)'}` | {len(docs)} | `{docs[0]['id']}` |")
    else:
        L.append("_None._")

    L += ["", "## 1c. The bill only MODIFIES prior session laws — the null is accurate", "",
          f"**{sum(len(d) for _, d, _, _ in modifies)} appropriations.** These bills "
          f"increase, decrease or amend amounts appropriated by earlier session laws "
          f"(\"is increased by $X\", \"Section 3, chapter 598, Oregon Laws 2023, is "
          f"amended to read\"). The recipient of each amount lives in the amended "
          f"chapter, not in this bill's own text — no agency name exists here to "
          f"extract. Joining these means resolving the amended chapter first, which is "
          f"future work, not parser work.", ""]
    if modifies:
        L += ["| appropriations | example bill |", "|---:|---|"]
        for name, docs, _, _ in sorted(modifies, key=lambda x: -len(x[1])):
            L.append(f"| {len(docs)} | `{docs[0]['id']}` |")
    else:
        L.append("_None._")

    L += ["", "## 1d. Multi-recipient itemization — no single recipient exists", "",
          f"**{sum(len(d) for _, d, _, _ in multi)} appropriations.** The bill "
          f"appropriates to several bodies in one itemized list (\"(1) To the Housing "
          f"and Community Services Department: ...\"). A single `appropriated_to` "
          f"cannot carry that without attributing the whole bill to one recipient; the "
          f"names are recorded per document under `recipients_in_itemization`. "
          f"Recipients named in separate \"there is appropriated to the X\" sentences "
          f"each get their own join (oregon-budget#85); the itemized shape here does not "
          f"say which amount belongs to which recipient, so it is not split — an honest "
          f"none beats a wrong one.", ""]
    if multi:
        L += ["| recipients (from the bill) | appropriations | example bill |", "|---|---:|---|"]
        for name, docs, _, _ in sorted(multi, key=lambda x: -len(x[1])):
            names = "; ".join(docs[0].get("recipients_in_itemization") or [])
            L.append(f"| {names} | {len(docs)} | `{docs[0]['id']}` |")
    else:
        L.append("_None._")

    L += ["", "## 2. Probable name variant — needs a human to confirm", "",
          f"**{sum(len(d) for _, d, _, _ in variant)} appropriations.** A registry entry "
          f"with a `das_agency_number` looks like the same body, usually differing only in "
          f"word order (\"State Forestry Department\" vs \"Department of Forestry\"). "
          f"**Suggestions are unverified** and were produced by exactly the fuzzy matching "
          f"`resolve_agency` refuses to apply. Confirm one by recording it in the "
          f"sibling's registry, not by loosening the matcher.", "",
          "| bill says | appropriations | suggested registry entry | code | overlap |",
          "|---|---:|---|---:|---:|"]
    for name, docs, best, score in sorted(variant, key=lambda x: -len(x[1])):
        L.append(f"| {name} | {len(docs)} | `{best['slug']}` | {best['das_agency_number']} "
                 f"| {score:.2f} |")

    L += ["", "## 3. In the registry, but no `das_agency_number` — cannot join", "",
          f"**{sum(len(d) for _, d, _, _ in nocode)} appropriations.** The body has a "
          f"registry entry (the bill's wording equals, or closely matches, a string the row "
          f"records), so this is NOT a missing agency. The row carries no "
          f"`das_agency_number`, so there is no number to join spending through; whether its "
          f"spending is recorded under a parent body's number has not been established here. "
          f"Nothing to join to; adding a number would mean inventing it.", "",
          "| bill says | appropriations | registry entry (no `das_agency_number`) |",
          "|---|---:|---|"]
    for name, docs, best, score in sorted(nocode, key=lambda x: -len(x[1])):
        L.append(f"| {name} | {len(docs)} | `{best['slug']}` |")

    cw = load_crosswalk()
    L += ["", "## 4. No registry counterpart", "",
          f"**{sum(len(d) for _, d, _, _ in absent)} appropriations.** The exact-only "
          f"matcher resolved none of these names against the registry, and the "
          f"content-word suggester below found nothing close enough to propose. THAT IS "
          f"ALL THIS SECTION MEASURES. Whether a body is absent because it issues no "
          f"administrative rules and so holds no OAR chapter — the registry is keyed on "
          f"chapter assignment — or because nobody has looked, is a decision, and "
          f"decisions live in `_meta/agency-crosswalk.yml`. The last column is that "
          f"file's, rendered here rather than restated: `reviewed` means somebody "
          f"established why there is no counterpart, `not-reviewed` means the mechanical "
          f"check found none and nobody has established why.", "",
          "| bill says | appropriations | closest registry entry (no code / low overlap) "
          "| recorded decision (`_meta/agency-crosswalk.yml`) |",
          "|---|---:|---|---|"]
    for name, docs, best, score in sorted(absent, key=lambda x: -len(x[1])):
        near = f"`{best['slug']}` ({score:.2f})" if best and score >= 0.4 else "—"
        L.append(f"| {name} | {len(docs)} | {near} | "
                 f"{crosswalk_decision(name, cw).replace('|', chr(92) + '|')} |")

    # ---- what this corpus does not read, and what it excluded, countable -----------------
    def seq(sections):
        return ", ".join(sections)

    in_scope = [fm for fm in load_bills() if enrollment_of(fm) is True
                and fm not in plan["out_of_range"]]
    joins_by_bill = collections.Counter(v["id"] for v, _ in plan["joins"])

    adj = [(fm, fm.get("adjustment_sections") or 0,
            fm.get("appropriation_adjustment_sections") or 0) for fm in in_scope
           if fm.get("adjustment_sections")]
    L += ["", "## 5. Adjustments to earlier appropriations -- not read", "",
          f"**{sum(a for _, a, _ in adj)} sections in {len(adj)} Enrolled bills** say that an "
          f"amount \"is increased by $N\" or \"is decreased by $N\" (for example \"the General "
          f"Fund appropriation made to the Oregon Health Authority by section 1 (7), chapter "
          f"591, Oregon Laws 2023, ... is increased by\"). The extractor does NOT read this "
          f"form: it names a body, but the figure changes an amount another Act appropriated, "
          f"so it is neither a new appropriation nor attributed to a recipient. A body whose "
          f"money in a bill comes only this way has **no join and no row in sections 1-4**; "
          f"one the bill also names in a \"there is appropriated to\" sentence has a join that "
          f"counts the appropriation sections only. `appropriation adjustments` is the part "
          f"that adjusts an \"appropriation made to\" a body; the rest adjust a limitation on "
          f"expenditures. Bills with a join are counted over the bills inside the "
          f"{mirror_span()} mirror that have an Enrolled document on file.", "",
          "| appropriation document | sections with an adjustment | appropriation adjustments "
          "| join documents built from the bill |", "|---|---:|---:|---:|"]
    for fm, a, b in sorted(adj, key=lambda x: x[0]["id"]):
        L.append(f"| `{fm['id']}` | {a} | {b} | {joins_by_bill.get(fm['id'], 0)} |")
    if not adj:
        L.append("| _none_ | 0 | 0 | 0 |")

    am = [(fm, e) for fm in in_scope for e in fm.get("amended_sections") or []]
    L += ["", "## 6. Sections that restate an earlier Act -- excluded", "",
          f"**{len(am)} sections in {len({fm['id'] for fm, _ in am})} Enrolled bills** open "
          f"\"Section N, chapter M, Oregon Laws YYYY, is amended to read\" and restate that "
          f"Act's appropriation. The recipient, amount and biennium are the earlier Act's, so "
          f"this bill is not credited with them: the body is no recipient of the bill and "
          f"no join rests on the section. The wording is the bill's own.", "",
          "| appropriation document | section | the section opens | body it names |",
          "|---|---|---|---|"]
    for fm, e in sorted(am, key=lambda x: (x[0]["id"], x[1]["section"])):
        L.append(f"| `{fm['id']}` | {e['section']} | {e['amends']} | "
                 f"{'; '.join(e['names'])} |")
    if not am:
        L.append("| _none_ | | | |")

    nb = [(fm, r) for fm in in_scope for r in fm.get("appropriation_recipients") or []
          if "biennium_fiscal_years" in r and not r["biennium_fiscal_years"]]
    L += ["", "## 7. Recipient sections that state no biennium -- no join", "",
          f"**{len(nb)} recipient entries in {len({fm['id'] for fm, _ in nb})} Enrolled "
          f"bills.** The sections name the body but state no \"biennium beginning/ending\" "
          f"(a continuing appropriation, or a \"period\" such as \"beginning on the effective "
          f"date of this 2022 Act and ending January 1, 2023\"). A join needs the fiscal years "
          f"the appropriation is for, and this corpus takes them from the section's own "
          f"biennium, never from the bill's first one, so no join is built from these sections "
          f"and none of their amounts is printed. A body that the bill also names in a section "
          f"with a biennium keeps its join, which says so.", "",
          "| appropriation document | recipient the bill names | sections | amounts stated "
          "(not attributed) |", "|---|---|---|---|"]
    for fm, r in sorted(nb, key=lambda x: (x[0]["id"], x[1]["name"])):
        amts = ", ".join(f"${a:,}" for a in r.get("stated_amounts") or []) or "none"
        L.append(f"| `{fm['id']}` | {r['name']} | {seq(r['sections'])} | {amts} |")
    if not nb:
        L.append("| _none_ | | | |")

    L += ["", "---", "",
          f"Appropriations whose biennium falls OUTSIDE {mirror_span()} are not listed here — "
          "they cannot be joined regardless of agency, because the expenditure mirror does "
          "not reach those years. See the README's coverage table.", ""]

    out = ROOT / "_meta" / "unresolved-agencies.md"
    out.write_text("\n".join(L))
    print(f"wrote {out.relative_to(ROOT)}")
    print(f"  {len(ne):>4} no Enrolled document on file (no join, by decision; section 0)")
    print(f"  {len(unk):>4} enrollment not known (no join; section 0b)")
    print(f"  {sum(len(d) for _,d,_,_ in blank):>4} bill leaves recipient blank (no fix exists)")
    print(f"  {sum(len(d) for _,d,_,_ in modifies):>4} modifies prior session laws (null is accurate)")
    print(f"  {sum(len(d) for _,d,_,_ in multi):>4} multi-recipient itemization (no single recipient)")
    print(f"  {sum(len(d) for _,d,_,_ in missing):>4} extraction genuinely failed (parser work)")
    print(f"  {sum(len(d) for _,d,_,_ in variant):>4} probable name variant (human confirms)")
    print(f"  {sum(len(d) for _,d,_,_ in nocode):>4} in registry, no das_agency_number (cannot join)")
    print(f"  {sum(len(d) for _,d,_,_ in absent):>4} no registry counterpart (correct)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--unresolved-report", action="store_true",
                    help="write _meta/unresolved-agencies.md — the work list of "
                         "appropriations that overlap the mirror but name an agency the "
                         "registry does not resolve")
    ap.add_argument("--allow-prune", action="store_true",
                    help="confirm a run that retires more than max(5, 10%%) of the existing "
                         "joins (oregon-budget#84 review A7); without it such a run stops "
                         "before deleting or writing anything")
    ap.add_argument("--registry", default=None,
                    help="path to executive-regulatory-frameworks' agencies.yml")
    ap.add_argument("--print-pin", action="store_true",
                    help="print the ERF commit ref pinned in _meta/erf-registry-pin.yml "
                         "and exit (oregon-budget#52) -- what CI reads before checking "
                         "out the sibling for the joins/ currency check")
    args = ap.parse_args()

    if args.print_pin:
        print(pinned_registry_ref())
        return 0

    import duckdb
    con = duckdb.connect()
    if args.check:
        return check(con)
    if args.unresolved_report:
        return unresolved_report(Path(args.registry) if args.registry else default_registry())

    registry = Path(args.registry) if args.registry else default_registry()
    by_name = load_registry_or_refuse(registry)
    if by_name is None:
        return 2

    cw = load_crosswalk()
    if not (cw.get("mapping") or {}):
        print(f"SKIPPED: no crosswalk at {CROSSWALK}. Join documents cannot record the "
              f"basis for the registry slug they carry, and this is NOT a pass.",
              file=sys.stderr)
        return 2

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    OUT.mkdir(exist_ok=True)
    plan = plan_joins(load_bills(), by_name)
    docs = {}
    for fm, org in plan["joins"]:
        doc_id, text = build(fm, org, con, today, cw)
        docs[doc_id] = text
    try:
        removed = apply_joins(OUT, docs, allow_large=args.allow_prune)
    except PruneRefused as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 1
    partial_n = sum(biennium_coverage(fm["biennium_fiscal_years"])[2] == "partial"
                    for fm, _ in plan["joins"])

    print(f"{len(plan['joins'])} join document(s) -> {OUT.relative_to(ROOT)}/")
    print(f"  {len(removed)} stale join document(s) removed (no longer produced)")
    print(f"  {len(plan['out_of_range'])} appropriation(s) fall outside the mirror's "
          f"{mirror_span()} range and CANNOT be joined")
    print(f"  {len(plan['no_enrolled'])} appropriation(s) with no Enrolled document on file: "
          f"no join, listed in _meta/unresolved-agencies.md")
    print(f"  {len(plan['unknown'])} appropriation(s) of unknown enrollment (no version "
          f"list, or session not confirmed closed): no join, listed in section 0b")
    print(f"  {partial_n} joined appropriation(s) cover only part of their biennium in the "
          f"mirror (marked biennium_coverage: partial)")
    print(f"  {len(plan['unresolved'])} enrolled appropriation(s) overlap the mirror but "
          f"name an agency that does not resolve exactly:")
    for fm in plan["unresolved"]:
        print(f"    {fm['id']}: {(fm.get('appropriated_to') or '')[:48]!r}")
    print("\nEvery join is human_reviewed: false, and links an entity and a period — "
          "never dollars to dollars.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
