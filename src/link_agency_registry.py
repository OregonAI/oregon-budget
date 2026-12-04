#!/usr/bin/env python3
"""Validate _meta/agency-crosswalk.yml — every agency string is a recorded DECISION.

  python3 src/link_agency_registry.py --check            # CI: committed data only
  python3 src/link_agency_registry.py --verify-registry  # local: slugs + numbers vs ERF
  python3 src/link_agency_registry.py --stamp            # write basis into joins/, slug+basis into expenditures/

Adapted from oregon-audits/src/link_agency_registry.py, which in turn adapts
oregon-kpm's. Same shape, same --check / --verify-registry split, same governing
principle: an entry under `unmapped` is a decision with a stated reason, never a blank.

WHAT IS DELIBERATELY DIFFERENT HERE. Those corpora crosswalk one name space; this one
records two. Expenditure documents carry `agency_name`, an abbreviated all-caps string
from the state feed, and it is the REQUIRED domain — a string in neither block is a
failure. Bill documents carry `appropriated_to`, resolved at build time by
src/build_joins.py and out of scope for #23, so those strings are PERMITTED but not
required. The orphan check runs against the union, which is what lets the bodies
_meta/unresolved-agencies.md finds no counterpart for be recorded here without being
reported as entries matching nothing.

CI MUST NOT NEED ERF. --check reads only what is committed in this repo.
--verify-registry is the sibling-dependent half, and it exits 2 — never 0 — when the
sibling is absent, because reporting "verified" for a comparison that never ran is the
failure this platform keeps rediscovering.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections.abc import Sequence
from pathlib import Path

import yaml

from corpus_toolkit.crosswalk import names_agree

ROOT = Path(__file__).resolve().parent.parent
EXPENDITURES = ROOT / "expenditures"
BILLS = ROOT / "bills"
JOINS = ROOT / "joins"
CROSSWALK = ROOT / "_meta" / "agency-crosswalk.yml"

REGISTRY_CORPUS = "executive-regulatory-frameworks"
REGISTRY_CANDIDATES = [
    ROOT.parent / "executive-regulatory-frameworks" / "_meta" / "catalog" / "agencies.yml",
]

MAPPING_BASES = {"exact", "das_number", "alias"}
UNMAPPED_BASES = {"reviewed", "not-reviewed"}
# Words that look like a reason and state none.
PLACEHOLDERS = {"todo", "tbd", "n/a", "na", "none", "-", "--", "?", "unknown",
                "fixme", "xxx", "tk", "pending", "see above"}


def frontmatter(path: Path) -> dict:
    parts = path.read_text(encoding="utf-8", errors="replace").split("---\n", 2)
    return yaml.safe_load(parts[1]) if len(parts) >= 3 else {}


def load_crosswalk(path: Path = CROSSWALK) -> dict:
    if not path.is_file():
        sys.exit(f"missing {path}")
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def corpus_names(root: Path = EXPENDITURES) -> dict[str, int]:
    """{expenditure agency_name: document count}. The REQUIRED domain."""
    out: dict[str, int] = {}
    for p in sorted(root.glob("*.md")):
        name = frontmatter(p).get("agency_name")
        if name:
            out[name] = out.get(name, 0) + 1
    return out


def bill_names(root: Path = BILLS) -> dict[str, int]:
    """{bill appropriated_to: document count}. The PERMITTED domain."""
    out: dict[str, int] = {}
    for p in sorted(root.glob("*.md")):
        fm = frontmatter(p)
        # Every recipient the bill names, not just the first (oregon-budget#85): section 4
        # of the unresolved report can now name any of them, and the crosswalk's decision
        # about that body must count as inside the domain, not as naming "no document".
        names = {(fm.get("appropriated_to") or "").strip()}
        names |= {(r.get("name") or "").strip()
                  for r in fm.get("appropriation_recipients") or []}
        for name in sorted(n for n in names if n):
            out[name] = out.get(name, 0) + 1
    return out


SECTION_4_RE = re.compile(r"^## 4\..*$", re.M)


def report_bodies(text: str) -> list[str]:
    """The bodies named in section 4 of _meta/unresolved-agencies.md.

    Parsed from the COMMITTED markdown rather than recomputed, because recomputing that
    section means re-running the report's fuzzy suggester against ERF — and --check must
    pass with no sibling present. What is being gated is what the committed report SAYS,
    which is the thing a reader reads.
    """
    m = SECTION_4_RE.search(text)
    if not m:
        return []
    body = text[m.end():].split("\n## ", 1)[0].split("\n---", 1)[0]
    out = []
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        first = cells[0]
        if not first or set(first) <= set("-: ") or first.lower() == "bill says":
            continue
        out.append(first)
    return out


SECTION_3_RE = re.compile(r"^## 3\..*$", re.M)


def nocode_bodies(text: str) -> list[str]:
    """The bodies named in section 3 of _meta/unresolved-agencies.md: in the registry, with no
    das_agency_number. A crosswalk `unmapped` entry about one of them records what the
    registry holds, so it is not an orphan (a body the registry has by name used to be filed
    under section 4, "no counterpart", and the entry was found there)."""
    m = SECTION_3_RE.search(text)
    if not m:
        return []
    body = text[m.end():].split("\n## ", 1)[0].split("\n---", 1)[0]
    out = []
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        first = [c.strip() for c in line.strip("|").split("|")][0]
        if not first or set(first) <= set("-: ") or first.lower() == "bill says":
            continue
        out.append(first)
    return out


def unjoined_bodies(text: str) -> list[str]:
    """The recipients named by bills with no join AND not resolved by the registry: the rows
    of sections 0 (no Enrolled document on file) and 0b (enrollment not known) of
    _meta/unresolved-agencies.md whose `resolves in registry` cell is `no`.

    Since oregon-budget#84 section 4 lists only ENROLLED bills, so a crosswalk decision about
    a body that only an unjoined bill names would otherwise look orphaned. The decision is
    still findable, in section 0 -- but ONLY for a body the registry has no counterpart for,
    which is exactly what section 4 always held. A `yes` row (the registry resolves the name)
    must not vouch for a "no registry counterpart" reason, or this gate would be weaker than
    before #84; so a report without the column vouches for nothing.
    """
    out = []
    for heading in (r"^## 0\..*$", r"^## 0b\..*$"):
        m = re.search(heading, text, re.M)
        if not m:
            continue
        body = text[m.end():].split("\n## ", 1)[0]
        col = None
        for line in body.splitlines():
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if cells and cells[0].lower() == "appropriation document":
                col = next((i for i, c in enumerate(cells)
                            if c.lower() == "resolves in registry"), None)
                continue
            if col is None or len(cells) <= max(col, 1) or set(cells[0]) <= set("-: "):
                continue
            if cells[col] == "no" and cells[1] and cells[1] != "—" and cells[1] not in out:
                out.append(cells[1])
    return out


def check_report_readable(text: str | None) -> list[str]:
    """The section-4 gate's own precondition, checked separately.

    Written after a review pointed out that the gate passed silently when the report was
    missing or its heading no longer matched — a gate whose input cannot be read reports
    "checked" for a comparison that never ran, which is the exact failure mode this repo's
    CI comments keep naming. Absent input is a FAILURE here, never a skip.
    """
    if text is None:
        return ["_meta/unresolved-agencies.md is missing, so the crosswalk could not be "
                "checked against it — regenerate it with "
                "`python3 src/build_joins.py --unresolved-report`"]
    if not SECTION_4_RE.search(text):
        return ["_meta/unresolved-agencies.md has no section 4 heading (`## 4.`), so the "
                "crosswalk could not be checked against it — the report's shape changed "
                "and this gate was not read"]
    if not report_bodies(text):
        return ["section 4 of _meta/unresolved-agencies.md parsed to zero bodies — either "
                "the table shape changed or the rows were removed; either way nothing "
                "was checked"]
    return []


def check(cw: dict, names: dict[str, int], bills: dict[str, int],
          stamped: list[dict], section_4_bodies: Sequence[str] = (),
          unslugged: list[dict] = (),
          unjoined_bodies: Sequence[str] = (),
          nocode_bodies: Sequence[str] = ()) -> list[str]:
    """Committed-data-only validation. Never touches the sibling.

    Returns a list of problems, each NAMING the offending string — a count alone sends
    the reader back to diff two files by hand.
    """
    mapping = cw.get("mapping") or {}
    unmapped = cw.get("unmapped") or {}
    bad: list[str] = []

    missing = sorted(set(names) - set(mapping) - set(unmapped))
    if missing:
        # An agency nobody has classified is the state this file exists to make impossible.
        bad.append(f"{len(missing)} expenditure agency_name string(s) in neither mapping "
                   f"nor unmapped: {missing[:5]}")

    both = sorted(set(mapping) & set(unmapped))
    if both:
        bad.append(f"{len(both)} string(s) are both mapped and unmapped: {both[:5]}")

    # The domain is the UNION: expenditure agency_name (required) plus bill
    # appropriated_to (permitted). An entry outside it names nothing in the corpus.
    domain = set(names) | set(bills)
    stale = sorted((set(mapping) | set(unmapped)) - domain)
    if stale:
        bad.append(f"{len(stale)} crosswalk entry/entries name a string no document "
                   f"contains: {stale[:5]}")

    for k, v in sorted(mapping.items()):
        if not isinstance(v, dict):
            bad.append(f"{k}: mapping entry is not a block")
            continue
        if not v.get("slug"):
            bad.append(f"{k}: mapping entry has no slug")
        basis = v.get("basis")
        if basis not in MAPPING_BASES:
            bad.append(f"{k}: basis={basis!r} (must be one of {sorted(MAPPING_BASES)})")
        # `das_number` asserts that a NUMBER joins the two sides. An entry claiming it
        # without naming the number asserts nothing --verify-registry can re-test.
        if basis == "das_number" and not v.get("das_agency_number"):
            bad.append(f"{k}: basis=das_number requires a das_agency_number")
        # An alias asserts an identity the names do not state and no number carries, so
        # it must say why and who accepted it. This is the rule that stops a fuzzy
        # suggestion being quietly promoted into a fact.
        if basis == "alias":
            for field in ("note", "reviewed_by", "reviewed_on"):
                if not v.get(field):
                    bad.append(f"{k}: basis=alias requires {field}")

    for k, v in sorted(unmapped.items()):
        if not isinstance(v, dict):
            bad.append(f"{k}: unmapped entry is not a block")
            continue
        reason = (v.get("reason") or "").strip()
        if not reason or reason.lower().rstrip(".") in PLACEHOLDERS:
            # "we looked and there is no counterpart" and "nobody has looked yet" must
            # not be the same state, and a blank makes them one.
            bad.append(f"{k}: unmapped entries require a reason "
                       f"(got {v.get('reason')!r})")
        if not (v.get("checked") or "").strip():
            # What was TESTED, kept apart from what was CONCLUDED.
            bad.append(f"{k}: unmapped entries require a `checked` line saying what was "
                       f"actually tested")
        basis = v.get("basis")
        if basis not in UNMAPPED_BASES:
            bad.append(f"{k}: basis={basis!r} (must be one of {sorted(UNMAPPED_BASES)})")
        # `reviewed` is the POSITIVE claim. Making it attributable is what stops it being
        # the default word for an absence nobody investigated.
        if basis == "reviewed" and not (v.get("source")
                                        or (v.get("reviewed_by") and v.get("reviewed_on"))):
            bad.append(f"{k}: basis=reviewed requires a `source` it was carried from, or "
                       f"a reviewed_by and reviewed_on")

    # Section 4 of the generated report may not name a body this file has not decided:
    # that is what makes the crosswalk the source of record for those reasons rather than
    # a second place they are written down.
    undecided = sorted({b for b in section_4_bodies
                        if b not in mapping and b not in unmapped})
    if undecided:
        bad.append(f"{len(undecided)} body/bodies in section 4 of "
                   f"_meta/unresolved-agencies.md have no crosswalk entry: {undecided[:5]}")

    # ... AND THE OTHER WAY ROUND, because a one-sided gate is defeated by editing the
    # file it gates: drop a row from section 4 and the assertion disappears instead of
    # failing. An unmapped entry keyed on a bill string exists to carry that section's
    # reason, so it must still be found there. Deleting information is now a failure, not
    # a way to pass.
    if section_4_bodies:
        orphaned = sorted(k for k in unmapped
                          if k in bills and k not in names
                          and k not in set(section_4_bodies) | set(unjoined_bodies)
                          | set(nocode_bodies))
        if orphaned:
            bad.append(f"{len(orphaned)} unmapped entry/entries carry a reason for a bill "
                       f"string that sections 0, 3 and 4 of _meta/unresolved-agencies.md no longer "
                       f"name — regenerate the report, or say in the entry why it is "
                       f"recorded here: {orphaned[:5]}")

    bad += check_stamps(mapping, stamped, unslugged)
    return bad


def by_das_number(mapping: dict) -> tuple[dict[str, dict], list[str]]:
    """{das_agency_number: entry}, plus the numbers two entries disagree about.

    The feed respells an agency without renumbering it — 845 appears as both "LIQUOR
    CONTROL CMSN" and "LIQUOR & CANNABIS COM, OR" — so several keys legitimately share a
    number. What is NOT legitimate is two of them resolving to different slugs: the number
    is the join key documents are stamped through, so it has to answer once.
    """
    out: dict[str, dict] = {}
    conflicts: list[str] = []
    for k, v in sorted(mapping.items()):
        n = str(v.get("das_agency_number") or "")
        if not n:
            continue
        v = dict(v, crosswalk_key=k)
        prev = out.setdefault(n, v)
        if (prev.get("slug"), prev.get("basis")) != (v.get("slug"), v.get("basis")):
            conflicts.append(f"das_agency_number {n} resolves two ways: "
                             f"{prev.get('slug')}/{prev.get('basis')} and "
                             f"{v.get('slug')}/{v.get('basis')} ({k!r})")
    return out, conflicts


def expenditure_registry_fields(code: str, cw: dict) -> dict | None:
    """The four `agency_registry_*` fields for expenditure `agency_code` `code`, from the
    crosswalk alone -- no ERF sibling needed (oregon-budget#42).

    An expenditure document has no bill to match against, unlike a join -- its only
    handle on identity is `agency_code`, the same DAS number `by_das_number` keys the
    crosswalk's `das_number` entries by. So this reaches the same warrant
    `basis_provenance` computes for a join, from the same input, and the two must never
    read two different sources for one fact.

    Returns None, not a guess, when `code` is not in the crosswalk: an expenditure
    document has no slug asserted yet the way a join does, so an unmapped code is a
    document that stays unstamped -- exactly the remaining 8 of #42's 544, not a wrong
    answer for them.

    FIELD ORDER matches `build_joins.py`'s own writer (slug, basis, basis_key, corpus),
    not an arbitrary choice: this dict's key order is what both `build_documents.py`
    (via `**registry_fields(...)`) and `stamp_expenditures()` emit into frontmatter, and
    `stamp()` converges any already-slugged document to that same order (it strips and
    reinserts the basis pair immediately after the slug line). One order, read from one
    place, is what makes the committed tree a fixed point of BOTH writers -- see the
    round-trip test in test_agency_crosswalk.py. Before this was unified, `--stamp`
    reordered every one of the 536 committed expenditure documents on its first run,
    because `build_documents.py` had written corpus before the basis pair.
    """
    index, conflicts = by_das_number(cw.get("mapping") or {})
    if conflicts:
        raise KeyError("; ".join(conflicts))
    entry = index.get(str(code))
    if not entry:
        return None
    return {
        "agency_registry_slug": entry["slug"],
        "agency_registry_basis": entry["basis"],
        "agency_registry_basis_key": entry["crosswalk_key"],
        "agency_registry_corpus": REGISTRY_CORPUS,
    }


def check_stamps(mapping: dict, stamped: list[dict],
                 unslugged: list[dict] = ()) -> list[str]:
    """The gate between the crosswalk and the documents that repeat it.

    Both assert a registry slug. Nothing made them agree before this: a join document
    could carry a slug the crosswalk resolves differently, or none at all, and every gate
    in the repo stayed green. Each entry of `stamped` is one document's
    {id, agency_code, agency_registry_slug, agency_registry_basis}.

    `unslugged` is the OTHER direction of the same gate (oregon-budget#42 follow-up): a
    document whose `agency_code` the crosswalk maps but which carries no
    `agency_registry_slug` at all is not merely unstamped, it is a LOST stamp if it is an
    expenditure document -- `stamped_docs()` never looks at it, so nothing previously
    caught one going missing (a mutation test confirmed: deleting the four
    `agency_registry_*` lines from a committed expenditure document left `--check`
    exiting 0). Pass `unslugged_expenditure_docs()` here to close that.

    GROUPED, one line per KIND of disagreement, naming up to five documents and the total.
    474 identical lines is not a more precise report than one line saying 474 — it is the
    same report with the count buried, and it is how a reader stops reading CI output.
    """
    index, bad = by_das_number(mapping)
    unknown, wrong_slug, no_basis, wrong_basis, wrong_key = [], [], [], [], []
    for doc in stamped:
        code = str(doc.get("agency_code") or "")
        entry = index.get(code)
        if entry is None:
            unknown.append(f"{doc.get('id')} (das number {code!r})")
            continue
        if doc.get("agency_registry_slug") != entry.get("slug"):
            # A wrong slug is not what --stamp repairs -- it never touches the slug
            # value, only the basis pair beside it -- so name the tool that actually
            # would: whichever generator owns this document's content root.
            root = Path(doc["path"]).parent.name if doc.get("path") else None
            remedy = "python3 src/build_documents.py" if root == "expenditures" \
                else "python3 src/build_joins.py"
            wrong_slug.append(f"{doc.get('id')}: {doc.get('agency_registry_slug')!r} vs "
                              f"crosswalk {entry.get('slug')!r} for das number {code} "
                              f"— run `{remedy}`")
        if not doc.get("agency_registry_basis"):
            no_basis.append(str(doc.get("id")))
        elif doc["agency_registry_basis"] != entry.get("basis"):
            wrong_basis.append(f"{doc.get('id')}: {doc['agency_registry_basis']!r} vs "
                               f"crosswalk {entry.get('basis')!r}")
        # The KEY is what makes the stamped basis attributable: it names the string the
        # basis is a claim about, which is the expenditure feed's spelling and NOT this
        # document's own `appropriated_to`. Without it the basis reads as a description
        # of a resolution it did not describe.
        if not doc.get("agency_registry_basis_key"):
            wrong_key.append(f"{doc.get('id')}: no agency_registry_basis_key")
        elif doc["agency_registry_basis_key"] != entry.get("crosswalk_key"):
            wrong_key.append(f"{doc.get('id')}: {doc['agency_registry_basis_key']!r} vs "
                             f"crosswalk key {entry.get('crosswalk_key')!r}")

    missing_stamp = []
    for doc in unslugged:
        code = str(doc.get("agency_code") or "")
        if code in index:
            missing_stamp.append(f"{doc.get('id')} (das number {code!r})")

    def line(items: list[str], msg: str) -> None:
        if items:
            bad.append(f"{len(items)} document(s) {msg}: {items[:5]}"
                       + (" ..." if len(items) > 5 else ""))

    line(unknown, "carry agency_registry_slug for an agency the crosswalk does not map")
    line(wrong_slug, "carry an agency_registry_slug the crosswalk disagrees with")
    line(no_basis, "carry agency_registry_slug but no agency_registry_basis — run "
                   "`python3 src/link_agency_registry.py --stamp`")
    line(wrong_basis, "carry an agency_registry_basis the crosswalk disagrees with — run "
                      "`python3 src/link_agency_registry.py --stamp`")
    line(wrong_key, "carry a missing or wrong agency_registry_basis_key, so the stamped "
                    "basis names no string it is a claim about — run "
                    "`python3 src/link_agency_registry.py --stamp`")
    line(missing_stamp, "have an agency_code the crosswalk maps but carry no "
                        "agency_registry_slug at all — run "
                        "`python3 src/link_agency_registry.py --stamp`")
    return bad


def find_registry(explicit: str | None) -> Path | None:
    if explicit:
        p = Path(explicit)
        return p if p.is_file() else None
    return next((p for p in REGISTRY_CANDIDATES if p.is_file()), None)


def registry_index(path: Path) -> dict[str, dict]:
    """{slug: {oar_name, das_agency_number}} from ERF's committed registry.

    Reads `das_agency_number` only -- oregon-budget#49's hard switch, no fallback. ERF
    writes both keys today and asserts them equal, so this resolves against ERF exactly as
    it stands; a `das_agency_number or budget_agency_code` fallback would buy independence
    that equality check already guarantees, and would then need a second change to remove
    when ERF#177 retires the alias.
    """
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    out = {}
    for o in data.get("organizations") or []:
        if not o.get("slug"):
            continue
        code = o.get("das_agency_number")
        out[o["slug"]] = {"oar_name": o.get("oar_name"),
                          "das_agency_number": str(code) if code else None}
    return out


def verify_registry(cw: dict, index: dict[str, dict]) -> list[str]:
    """Every claim this file makes ABOUT the registry, re-tested against the registry.

    Three claims, three checks. The slug must exist. A `das_number` basis must name the
    number ERF actually records, because that number IS the warrant. An `exact` basis must
    still match the registry's `oar_name` — the side of ADR 0003's name split that
    OAR-derived joins match — so an upstream chapter retitle surfaces as a failure instead
    of as a sentence that quietly stopped being true.
    """
    bad = []
    for k, v in sorted((cw.get("mapping") or {}).items()):
        if not isinstance(v, dict):
            continue
        slug = v.get("slug")
        entry = index.get(slug or "")
        if entry is None:
            bad.append(f"{k!r}: slug {slug!r} is not in the ERF registry")
            continue
        want = v.get("das_agency_number")
        if want and str(want) != (entry.get("das_agency_number") or ""):
            bad.append(f"{k!r}: das_agency_number {str(want)!r} but the registry records "
                       f"{entry.get('das_agency_number')!r} for {slug!r}")
        if v.get("basis") == "exact" and not names_agree(k, entry.get("oar_name") or ""):
            bad.append(f"{k!r}: claims basis: exact but the registry's oar_name for "
                       f"{slug!r} is {entry.get('oar_name')!r}")
    return bad


# Words that name a KIND of body, not a body. A registry `name` made only of these ("Board of
# the State", "Commission") would equal the bill's wording of any body of that kind. Chosen
# from the pinned registry (ERF 6f139e5, 2026-12-03): its 80 coded names run from two words
# ("Judicial Department", "Employment Department", "Legislative Assembly") to nine, and every
# one has at least one word outside this set -- so the gate refuses what no real name is,
# rather than a length that would have refused three real bodies.
GENERIC_NAME_WORDS = frozenset({
    "of", "the", "and", "for", "state", "oregon", "department", "office", "commission", "board",
    "division", "authority", "agency", "committee", "council"})
MIN_NAME_WORDS = 2


def _key(s: str) -> str:
    return s.replace("\u2019", "'").replace("\u2018", "'").strip().lower()


def _variants(k: str) -> tuple[str, ...]:
    """The spellings `build_joins.resolve_agency` tries for a bill's wording `k` (already
    normalised): itself, with "oregon " added, without "oregon ", without "state "."""
    return (k, f"oregon {k}", k.removeprefix("oregon "), k.removeprefix("state "))


def _reaches(x: str, y: str) -> bool:
    """Would a bill's wording of one of these (already normalised) strings resolve to the other:
    equal, or one is the other's Oregon/State variant."""
    return x == y or x in _variants(y) or y in _variants(x)


def _unsafe_key(k: str) -> bool:
    """Too short, or made only of words that name a KIND of body, to be a join key."""
    words = k.split()
    return len(words) < MIN_NAME_WORDS or not set(words) - GENERIC_NAME_WORDS


def registry_key_problems(orgs: list[dict]) -> list[str]:
    """Problems that make a registry string unsafe as a join key (oregon-budget#85 review,
    finding 8; second review, finding 9). Empty when it is safe.

    `build_joins.erf_agencies` keys each coded row (one with a das_agency_number) on its
    `oar_name`, its aliases and, last, its `name`. A bill's wording resolves to whichever row
    holds the string or one of its Oregon/State variants. So this fails when

      * a key (oar_name, alias or name) is held by two coded rows, or a `name` reaches another
        coded row's key through a variant: a bill saying that name would resolve to a body
        other than the one it names;
      * a coded row's alias equals, or reaches through a variant, the name of a row with NO
        das_agency_number, or an uncoded row's alias reaches a coded row's name: a bill naming
        the uncoded body would join, silently, to another body's number;
      * a `name` of a coded row has fewer than MIN_NAME_WORDS words, or no word outside
        GENERIC_NAME_WORDS; an alias or `oar_name` has no word outside GENERIC_NAME_WORDS (an
        acronym alias such as "OHA" is one word and legitimate): it would equal the wording of
        any body of that kind.

    Rows with no das_agency_number are never join keys, so they are checked only against the
    coded rows' keys above. Each problem names the rows and the string.
    """
    coded = [o for o in orgs if o.get("das_agency_number")]
    uncoded = [o for o in orgs if not o.get("das_agency_number") and o.get("slug")]
    holders: dict[str, set[str]] = {}
    for o in coded:
        for k in [o.get("oar_name"), *(o.get("aliases") or []), o.get("name")]:
            if k:
                holders.setdefault(_key(k), set()).add(o["slug"])
    bad: list[str] = []
    for k, slugs in sorted(holders.items()):
        if len(slugs) > 1:
            bad.append(f"the join key {k!r} is held by {len(slugs)} registry rows "
                       f"({', '.join(sorted(slugs))}): a bill's wording of it resolves to "
                       f"whichever the generator sees last")
    for o in coded:
        name = o.get("name")
        if name:
            k = _key(name)
            if _unsafe_key(k):
                bad.append(f"{o['slug']}: name {name!r} is too short or too generic to be a "
                           f"join key (needs at least {MIN_NAME_WORDS} words and one that "
                           f"names a body, not a kind of body)")
            for v in _variants(k):
                other = holders.get(v, set()) - {o["slug"]}
                if v != k and other:
                    bad.append(f"{o['slug']}: name {name!r} reaches the join key {v!r} of "
                               f"{', '.join(sorted(other))} through the Oregon/State "
                               f"variants resolve_agency tries")
        for field, strings in (("alias", o.get("aliases") or []),
                               ("oar_name", [o["oar_name"]] if o.get("oar_name") else [])):
            for s in strings:
                # No length floor here: an acronym alias ("OHA", "DAS") is one word and is the
                # point of an alias. Only a string made of kind-of-body words alone is refused.
                if not set(_key(s).split()) - GENERIC_NAME_WORDS:
                    bad.append(f"{o['slug']}: {field} {s!r} is too generic to be a join key "
                               f"(every word names a kind of body, not a body)")
    for u in uncoded:
        for c in coded:
            for a in c.get("aliases") or []:
                if u.get("name") and _reaches(_key(a), _key(u["name"])):
                    bad.append(f"{c['slug']}: alias {a!r} reaches the name {u['name']!r} of "
                               f"{u['slug']}, a row with no das_agency_number: a bill naming "
                               f"{u['name']!r} would join to {c['slug']}")
            for a in u.get("aliases") or []:
                if c.get("name") and _reaches(_key(a), _key(c["name"])):
                    bad.append(f"{u['slug']}: alias {a!r} (a row with no das_agency_number) "
                               f"reaches the name {c['name']!r} of {c['slug']}")
    return bad


def splice_fields(text: str, anchor: re.Pattern, insert: str,
                  strip: re.Pattern | None = None) -> str | None:
    """Splice `insert` into `text`'s frontmatter, immediately after the line `anchor`
    matches (keeping `anchor`'s own capture group 1), first deleting any lines `strip`
    matches. `None` when `anchor` finds nothing to anchor on -- the caller's SKIP case.

    The one place both `stamp()` and `stamp_expenditures()` touch a document's bytes.
    Before this was shared, the two re-implemented the same split/anchor/rebuild by hand
    with two different field orders -- and the divergence, not the duplication itself, is
    what made a committed expenditure document NOT a fixed point of `--stamp` (#42's
    round-trip test guards the fix; see `expenditure_registry_fields`'s docstring).
    """
    _, head, body = text.split("---\n", 2)
    if strip is not None:
        head = strip.sub("", head)
    if not anchor.search(head):
        return None
    return f"---\n{anchor.sub(lambda m: m.group(1) + insert, head, count=1)}---\n{body}"


STAMP_RE = re.compile(r"^agency_registry_basis(_key)?: .*\n", re.M)
SLUG_ANCHOR = re.compile(r"^(agency_registry_slug: .*\n)", re.M)


def stamped_docs(roots=(JOINS, EXPENDITURES, BILLS)) -> list[dict]:
    """Every committed document carrying `agency_registry_slug`, as the four fields the
    stamp gate compares. Read across all content roots, not just joins/, so that stamping
    a new root later cannot slip past the gate by being somewhere nobody looked."""
    out = []
    for root in roots:
        for p in sorted(root.glob("*.md")):
            fm = frontmatter(p)
            if fm.get("agency_registry_slug"):
                out.append({"id": fm.get("id") or p.stem,
                            "path": p,
                            "agency_code": str(fm.get("agency_code") or ""),
                            "agency_registry_slug": fm.get("agency_registry_slug"),
                            "agency_registry_basis": fm.get("agency_registry_basis"),
                            "agency_registry_basis_key":
                                fm.get("agency_registry_basis_key")})
    return out


def stamp(mapping: dict, docs: list[dict] | None = None) -> tuple[int, int]:
    """Write `agency_registry_basis` into each slugged document. (examined, changed).

    Inserts or corrects exactly that one line and touches nothing else, so a document
    built before the crosswalk existed is not re-ingested — which would re-stamp
    `retrieved` dates nothing else changed. Idempotent; a second run is a no-op.
    """
    index, _ = by_das_number(mapping)
    examined = changed = 0
    for doc in stamped_docs() if docs is None else docs:
        entry = index.get(doc["agency_code"])
        if not entry:
            continue
        examined += 1
        p = doc["path"]
        text = p.read_text(encoding="utf-8")
        # Immediately after the slug it qualifies, so the warrant sits beside the claim.
        want = (f"agency_registry_basis: {entry['basis']}\n"
                + "agency_registry_basis_key: "
                + yaml.safe_dump(entry["crosswalk_key"], default_flow_style=True,
                                 allow_unicode=True).removesuffix("\n...\n") + "\n")
        new = splice_fields(text, SLUG_ANCHOR, want, strip=STAMP_RE)
        if new is None:
            print(f"SKIP {p.name}: no agency_registry_slug line to anchor on",
                  file=sys.stderr)
            continue
        if new != text:
            p.write_text(new, encoding="utf-8")
            changed += 1
    return examined, changed


def unslugged_expenditure_docs(root: Path = EXPENDITURES) -> list[dict]:
    """Expenditure documents with an `agency_code` but no `agency_registry_slug` yet --
    the 536-of-544 oregon-budget#42 is about. `stamped_docs()` deliberately excludes
    these (it reads only documents that ALREADY carry a slug, because for a join the
    slug is asserted by `build_joins.py` from the bill side); this is the other half."""
    out = []
    for p in sorted(root.glob("*.md")):
        fm = frontmatter(p)
        if fm.get("agency_registry_slug"):
            continue
        code = str(fm.get("agency_code") or "")
        if code:
            out.append({"id": fm.get("id") or p.stem, "path": p, "agency_code": code})
    return out


REGISTRY_FIELD_ANCHOR = re.compile(r"^(agency_code: .*\n)", re.M)


def stamp_expenditures(mapping: dict, docs: list[dict] | None = None) -> tuple[int, int]:
    """Write all four `agency_registry_*` fields onto expenditure documents whose
    `agency_code` the crosswalk maps (#42). (examined, changed).

    Mechanically the same warrant `stamp()` writes beside an EXISTING slug on a join
    document -- here there is no existing slug to anchor on, so the whole block is
    inserted fresh, anchored after `agency_code` instead, which every expenditure
    document already carries.
    """
    examined = changed = 0
    for doc in (unslugged_expenditure_docs() if docs is None else docs):
        fields = expenditure_registry_fields(doc["agency_code"], {"mapping": mapping})
        if fields is None:
            continue
        examined += 1
        p = doc["path"]
        text = p.read_text(encoding="utf-8")
        want = "".join(f"{k}: "
                      + (yaml.safe_dump(v, default_flow_style=True, allow_unicode=True)
                         .removesuffix("\n...\n") if k == "agency_registry_basis_key"
                         else str(v))
                      + "\n" for k, v in fields.items())
        new = splice_fields(text, REGISTRY_FIELD_ANCHOR, want)
        if new is None:
            print(f"SKIP {p.name}: no agency_code line to anchor on", file=sys.stderr)
            continue
        if new != text:
            p.write_text(new, encoding="utf-8")
            changed += 1
    return examined, changed


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--verify-registry", action="store_true")
    ap.add_argument("--stamp", action="store_true")
    ap.add_argument("--registry", help="path to ERF's _meta/catalog/agencies.yml")
    args = ap.parse_args()

    cw = load_crosswalk()
    mapping, unmapped = cw.get("mapping") or {}, cw.get("unmapped") or {}

    if args.check:
        names, bills, docs = corpus_names(), bill_names(), stamped_docs()
        unslugged = unslugged_expenditure_docs()
        report = ROOT / "_meta" / "unresolved-agencies.md"
        text = report.read_text(encoding="utf-8") if report.is_file() else None
        problems = check_report_readable(text)
        problems += check(cw, names, bills, docs, report_bodies(text or ""), unslugged,
                          unjoined_bodies=unjoined_bodies(text or ""),
                          nocode_bodies=nocode_bodies(text or ""))
        for p in problems:
            print(f"FAIL  {p}", file=sys.stderr)
        reviewed = sum(1 for v in unmapped.values()
                       if isinstance(v, dict) and v.get("basis") == "reviewed")
        print(f"{len(names)} expenditure agency_name string(s); {len(mapping)} mapped, "
              f"{len(unmapped)} recorded as unmapped "
              f"({reviewed} with a reviewed reason, {len(unmapped) - reviewed} recorded "
              f"as NOT YET REVIEWED), {len(docs)} stamped document(s) checked.")
        return 1 if problems else 0

    if args.verify_registry:
        reg = find_registry(args.registry)
        if reg is None:
            # NOT a pass. A missing sibling means the check did not run, and exiting 0
            # would report "verified" for something nobody verified.
            print("SKIPPED: no ERF agency registry found. Checked:\n  " +
                  "\n  ".join(str(p) for p in REGISTRY_CANDIDATES) +
                  "\nClone executive-regulatory-frameworks beside this repo or pass "
                  "--registry. This is NOT a pass.", file=sys.stderr)
            return 2
        index = registry_index(reg)
        problems = verify_registry(cw, index)
        problems += registry_key_problems(
            (yaml.safe_load(reg.read_text(encoding="utf-8")) or {}).get("organizations") or [])
        for p in problems:
            print(f"FAIL  {p}", file=sys.stderr)
        print(f"{len(mapping)} mapped slug(s) and DAS number(s) checked against "
              f"{len(index)} organizations in {reg}; every coded row's join keys (oar_name, "
              f"aliases, name) are held by one row, no name or alias is too generic, and no "
              f"coded alias reaches the name of a row with no DAS number.")
        return 1 if problems else 0

    if args.stamp:
        examined, changed = stamp(mapping)
        print(f"{examined} slugged document(s) with a mapped agency; {changed} (re)stamped.")
        ex_examined, ex_changed = stamp_expenditures(mapping)
        print(f"{ex_examined} unslugged expenditure document(s) with a mapped agency_code; "
              f"{ex_changed} newly stamped.")
        return 0

    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
