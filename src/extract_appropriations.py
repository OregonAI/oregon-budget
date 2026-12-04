#!/usr/bin/env python3
"""Extract appropriation line items from oregon-legislature's mirrored bill text.

  python3 src/extract_appropriations.py --sibling ../oregon-legislature --session 2025R1
  python3 src/extract_appropriations.py --check    # re-verify every quoted line

THIS IS WHERE FABRICATION BECOMES POSSIBLE. Everything before this stage copied numbers
that already existed as numbers: a Socrata column of dollars became a Parquet column of
dollars, and a mismatch was catchable by reconciling against count(*) and sum(). Here a
number is being READ OUT OF PROSE, and a misparse produces a false fiscal claim with a
real bill citation attached to it — the most credible-looking wrong answer this platform
could emit.

So nothing this script produces is a finding. It produces CANDIDATES, every one marked
`human_reviewed: false`, each carrying the verbatim source line it came from so a reviewer
checks a quotation rather than trusting a regex.

THE MEASUREMENTS THAT SHAPED THE PARSER (207 bills, 2025R1, measured not assumed):

    96%  contain hyphenated line-wraps      <- the dominant hazard
    88%  say "biennium beginning"
    67%  say "the amount of $X"
    56%  say "out of the General Fund"
    34%  say "appropriated to the <Body>"   <- only a third; not a reliable anchor alone
    26%  carry numbered sub-items "(N) ... $X"

The 96% is why the text is reflowed before matching. PDF extraction breaks recipient names
mid-word — "distribution to the Carlson Col-\nlege of Veterinary Medicine" — and a
line-based regex records the recipient as "Carlson Col-". That is not a near-miss; it is a
different entity, and it would be indistinguishable from a real one in the output.

THE DOUBLE-COUNT, which is the same trap as budgeted-revenue's Totals row wearing new
clothes: a bill states an appropriation and then itemizes it.

    the amount of $22,500,000, which shall be allocated to Oregon State University
      (1) For the agricultural experiment station and branch stations, $12,000,000;
      (2) For the Oregon State University Extension Service, $8,800,000; and
      (3) For the Forest Research Laboratory, $1,700,000.

Summing every dollar figure gives $45,000,000 — exactly twice the appropriation. The
sub-items sum to the stated total exactly, and that reconciliation is BOTH the guard
against double-counting AND the evidence that the itemization was parsed completely. When
it fails, the bill is flagged rather than published with a plausible number.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "bills"
SIBLING_ID = "oregon-legislature"
MAINTAINER = "@dzinck"
DISCLAIMER = "NON-AUTHORITATIVE"

MARGIN_NUMBER = re.compile(r"\s*\d{1,2}\s*")
AMOUNT = re.compile(r"\$\s?(\d[\d,]*(?:\.\d{2})?)")
# The recipient of an appropriation.
#
# The article is OPTIONAL: bills write both "appropriated to the Department of Energy" and
# "appropriated to Oregon Health Authority".
#
# TERMINATORS, each one earned by a bill that the previous version got wrong:
#   ,                       the usual case
#   for                    stops the purpose clause: "appropriated to the Department of
#                           Education for the Educator Advancement Council" names the
#                           DEPARTMENT; the rest is what the money is for.
#                           EXCEPT for the three agency names that genuinely contain
#                           "for" — a bare terminator truncated "Commission for the Blind"
#                           to "Commission" in five separate biennia. The exception list is
#                           closed and derived from the registry (3 of 187 names), not
#                           guessed; widening `for` generally over-captured 3 bills.
#   out of                  "appropriated to X out of the General Fund"
#   to <lowercase>          "...Department to carry out section 2" over-ran into the verb.
#                           Requiring lowercase after `to` keeps "to the Commission" safe,
#                           since a name continues with a capital.
APPROPRIATED_TO = re.compile(
    r"appropriat(?:ed|ion)\s+to\s+(?:the\s+)?"
    r"([A-Z][A-Za-z’'&/.\- ]{3,70}?)"
    r"(?=,"
    r"|\s+for\s(?!the\s+Blind\b|Engineering\s+and\s+Land|Speech-Language)"
    r"|\s+out\s+of"
    r"|\s+to\s+[a-z])", re.I)

# A bill can leave the RECIPIENT blank too, not just the amount: the HB 5000-series budget
# templates read "is appropriated to ______, for the biennium beginning July 1, 2017, out
# of the General Fund, the amount of $___". 62 of the 68 documents with no captured agency
# are this, NOT a regex failure — the bill genuinely names nobody yet. Detected so the
# document can say so instead of looking like an extraction bug.
BLANK_RECIPIENT = re.compile(r"appropriat(?:ed|ion)\s+to\s+_{2,}", re.I)

# A bill that only MODIFIES appropriations made by prior session laws contains no
# "appropriated to <Body>" sentence in ANY form — the recipient lives in the amended
# chapter, not in this bill. Two shapes, both measured: amount amendments ("the amount
# ... is increased by $X" / "is decreased by $Y", 2017R1 SB 5508: 29 increases, 11
# decreases) and whole-section amendments ("Section 3, chapter 598, Oregon Laws 2023, is
# amended to read", 2024R1 HB 5203, an allocation schedule). An accurate null, previously
# reported as a parser failure; counted so the document (and build_joins' report) can say
# which it is.
MODIFIES_PRIOR = re.compile(r"is\s+(?:increased|decreased)\s+by", re.I)
AMENDS_PRIOR = re.compile(r"chapter\s+\d+,\s+Oregon\s+Laws\s+\d{4},\s+is\s+amended", re.I)
# A SECTION THAT AMENDS AN EARLIER ACT'S SECTION is not a new appropriation by this bill
# (oregon-budget#85 review, finding 3). "SECTION 165. Section 275, chapter 669, Oregon Laws
# 2021, is amended to read: Sec. 275. ... there is appropriated to the Housing and Community
# Services Department, for the biennium beginning July 1, 2021 ... $3,000,000" rewords a 2021
# grant; the money, the recipient and the biennium are the 2021 Act's. Only a section that
# OPENS this way is read as one: the phrase must be the first words of the section. The cited
# section may itself have been amended before ("as amended by section 122, chapter 21, Oregon
# Laws 2023 (Enrolled House Bill 5045), is amended to read"), so what lies between is
# unconstrained but may not cross a sentence end. The chapter is a number, or a blank run when
# the amended Act was enrolled in the same session and not yet chaptered (2024R1 SB 5701 section
# 501: "Section 40, chapter ___, Oregon Laws 2024 (Enrolled House Bill 5204), is amended to
# read"). Forms of "is amended to read" opening a section, over all 271 Enrolled bills: 38
# "Section N, chapter N, Oregon Laws"; 2 "... chapter ___, Oregon Laws"; 2 "... as amended by
# section N, chapter N ..."; and 2 "ORS N" (statute text, 2019R1 HB 2006 sections 1 and 5, which
# carry no figure and name no body, so they are not read as a restated appropriation).
AMENDS_HEAD = re.compile(
    r"SECTION\s+\d+[a-z]?\.\s+(?P<amends>Sections?\s+[^.]{0,400}?chapter\s+(?:\d+|_+),\s+Oregon\s+"
    r"Laws\s+\d{4}[^.]{0,300}?\bis\s+amended\s+to\s+read)", re.I)

# The MULTI-RECIPIENT construction (2023R1 HB 2983): "there is appropriated: (1) To the
# Housing and Community Services Department: (a) $35,000,000 for deposit ...". A colon,
# an item number and a capital "To" stand between "appropriated" and every recipient, and
# there are SEVERAL recipients — a shape the single appropriated_to field cannot represent
# without attributing the whole bill to one of them. Recipients are captured as a list and
# reported; ITEMIZED recipients get no per-recipient join (the list does not say which
# amount is whose, and a wrong single join is worse than an honest none). Recipients named
# in separate "there is appropriated to the X" sentences are another shape and DO each get
# one (`recipients_by_section`, oregon-budget#85). The terminator is a colon OR a
# comma: HB 2983's own two recipients split one each way ("To the Housing and Community
# Services Department:" / "To the Department of Land Conservation and Development, the
# amount of").
RECIPIENT_ITEM = re.compile(r"\(\d+\)\s+To\s+(?:the\s+)?([A-Z][A-Za-z’'&/.\- ]{3,70}?)[:,]")
AMOUNT_OF = re.compile(r"the\s+amount\s+of\s+\$\s?(\d[\d,]*(?:\.\d{2})?)")
# An EXPENDITURE LIMITATION is not an appropriation (oregon-budget#85 review, finding 1).
# "Notwithstanding any other law limiting expenditures, the amount of $17,942,354 is
# established for the biennium beginning July 1, 2017, as the maximum limit for payment of
# expenses from fees, moneys or other revenues ..." caps what an agency may spend of money it
# collects; no money is appropriated to anyone by it. It reads exactly like an appropriation to
# a parser that looks for "the amount of $N", so the sentence that FOLLOWS the figure decides:
# "is established" after it makes the figure a limitation. Measured over the 740 documents: 680
# such figures in 205 bills.
LIMITATION_AFTER = re.compile(r"\s*is\s+established\b")
# The itemized form: "the following amounts are established for the biennium beginning July 1,
# 2017, as the maximum limits for payment of expenses from fees ..., for the following
# purposes: (1) Chief Operating Office .... $ 19,412,859". 408 sections, whose line items are
# limits too.
LIMITATION_SECTION = re.compile(r"\b(?:is|are)\s+established\b[^.]{0,200}?\bmaximum\s+limits?\b",
                                re.I)
# The bill's OWN WORDS for a limitation, quoted on the page instead of a paraphrase of them
# (second review, finding 5): from "is established" to the end of the clause that says what the
# limit is for, e.g. "is established for the biennium beginning July 1, 2017, as the maximum
# limit for payment of administrative expenses by the Bureau of Labor and Industries". It stops
# before "from", where the bill names the fund, so the quote never claims a funding source. 214 of the 680
# figures limit federal funds or lottery moneys and 13 do not say "payment of expenses", so no
# fixed wording describes them all.
LIMITATION_WORDS = re.compile(
    r"\b(?:is|are)\s+established\b[^.]{0,250}?\bmaximum\s+limits?\s+for\s+[^,;.]*?"
    r"(?=\s+from\b|[,;.])")


def limitation_words(text: str) -> str | None:
    """The bill's own words establishing a limitation in `text`, whitespace collapsed; None when
    the text has no such clause (the verbatim line is then the only description)."""
    m = LIMITATION_WORDS.search(text)
    return " ".join(m.group(0).split()) if m else None


# An ADJUSTMENT to an earlier appropriation or limitation, which this extractor does NOT read:
# "the General Fund appropriation made to the Oregon Health Authority by section 1 (7), chapter
# 591, Oregon Laws 2023, for the biennium ending June 30, 2025, ..., is increased by $N".
# The recipient is named, but the figure changes an amount another Act appropriated, so it is
# neither a new appropriation nor something this parser attributes. Counted per bill so the
# unread part is measurable (oregon-budget#85 review, finding 4): `adjustment_sections` counts
# every section with "is increased by $" / "is decreased by $", and
# `appropriation_adjustment_sections` those that adjust an "appropriation made to" a body (the
# rest adjust a limitation on expenditures).
ADJUSTMENT = re.compile(r"is\s+(?:increased|decreased)\s+by\s+(?:\$|the\s+following)")
APPROPRIATION_ADJUSTMENT = re.compile(
    r"appropriation\s+made\s+to\b[^$]{0,600}?is\s+(?:increased|decreased)\s+by\s+\$")
SUBITEM = re.compile(r"\((\d+)\)\s*([^$]{0,160}?)\$\s?(\d[\d,]*(?:\.\d{2})?)")
FUND = re.compile(r"out\s+of\s+the\s+([A-Z][A-Za-z ]{2,40}?\s+Fund)", re.I)
# "beginning on July 1, 2021" (2021R1 HB 3281) as well as "beginning July 1, 2021".
BIENNIUM = re.compile(r"biennium\s+(beginning|ending)\s+(?:on\s+)?\w+\s+\d{1,2},\s*(\d{4})",
                      re.I)

# An APPROPRIATION WITH NO FIGURE YET. 2019R1 HB2020 reads, verbatim, "out of the General
# Fund, the amount of $ , which may be expended for compensation" — an introduced bill with
# the sum left blank. Every amount pattern above now requires a leading DIGIT, because
# `[\d,]+` matched the bare comma in "$ ," and money() then crashed on float(""). Declining
# to match it is necessary but not sufficient: a blank amount is an appropriation whose sum
# is UNSPECIFIED, which is a fact about the bill, and silently dropping it would let the
# document imply the bill appropriates nothing. Counted and reported instead.
BLANK_AMOUNT = re.compile(r"the\s+amount\s+of\s+\$\s*(?![\d])")


# The one place the corpus says what an absent Enrolled document does and does not show.
# The sibling's ingester keeps only an Introduced and an Enrolled document per measure
# (oregon-legislature `ingest_measures.py` WANTED_VERSIONS) and drops every other version, so
# an absent Enrolled document cannot say how far a bill got -- every sentence below is a
# claim about what the MIRROR holds, never about the bill's fate. Reused by the document
# banner, the get_document warning, the join_lookup note and the unresolved report so a
# wrong word is fixed once (oregon-budget#84 review A1).
NO_ENROLLED_FACT = "The legislature mirror has no Enrolled document on file for this measure."
MIRROR_SCOPE = ("The mirror keeps only Introduced and Enrolled documents and drops every "
                "other version")
ENROLLED_MEANS = "An Enrolled document means the bill passed both chambers."
NO_JOIN_BECAUSE = ("With no Enrolled document on file, no join to agency spending is built "
                   "for it.")


CLOSED_SESSIONS = ROOT / "_meta" / "closed-sessions.yml"
UNKNOWN_NO_LIST = "no version list"
UNKNOWN_OPEN_SESSION = "session not confirmed closed"


def load_closed_sessions(path: Path | None = None) -> dict[str, dict]:
    """The reviewed list of sessions whose mirror is treated as final: key -> basis.

    A session NOT in this file is not "a session with no enrolled bills" -- a session still
    running has none yet -- so its bills are unknown, not "no Enrolled document on file"
    (owner decision on oregon-budget#84, review A5). Only a person adds a key; the basis
    beside it is computed from the sibling (`--closed-session-basis`), and `--check
    --sibling` fails a listing whose basis no longer matches the sibling.
    """
    path = path or CLOSED_SESSIONS
    if not path.is_file():
        return {}
    return (yaml.safe_load(path.read_text()) or {}).get("sessions") or {}


def session_basis(sibling: Path, session: str) -> dict[str, str]:
    """What the sibling itself says about a session: the latest date any of its measure
    documents was retrieved, and the latest `measure_modified_date` (date part) among them.
    Read from the files, never typed from memory."""
    retrieved, modified = "", ""
    for p in sorted((sibling / "measures" / session).glob("*.md")):
        if p.name.startswith("_"):
            continue
        fm = yaml.safe_load(p.read_text().split("---\n", 2)[1])
        retrieved = max(retrieved, str(fm.get("retrieved") or ""))
        modified = max(modified, str(fm.get("measure_modified_date") or "")[:10])
    return {"retrieved": retrieved, "latest_measure_modified_date": modified}


def enrollment(versions, session_closed: bool) -> bool | None:
    """Is an Enrolled document on file? True / False / None (unknown).

    Read from the sibling measure document's `bill_text_versions_available`, which holds
    only whether an Introduced and an Enrolled document are on file (the sibling drops every
    other version). An Enrolled document means the bill passed both chambers; the mirror
    does not record the Governor's action, so this never says "enacted" or "signed"
    (oregon-budget#84).

    None -- no version list, or no Enrolled document in a session not confirmed closed -- is
    NOT False. An absent Enrolled document means something only once the session is over, so
    the corpus keeps the states apart: neither gets a join, but only False is reported as
    "no Enrolled document on file". An Enrolled document is positive evidence and holds in
    any session.
    """
    if not versions:
        return None
    if "Enrolled" in versions:
        return True
    return False if session_closed else None


def biennium_fiscal_years(word: str, year: str | int) -> list[int]:
    """The two Oregon fiscal years a biennium covers.

    THE ASSUMPTION, STATED because the plan named it the single most likely source of a
    plausible wrong number: Oregon's fiscal year runs July 1 to June 30 and is NAMED for
    the calendar year it ends in, so FY2025 = 1 Jul 2024 - 30 Jun 2025. Therefore

        "biennium beginning July 1, 2025"  -> FY2026, FY2027
        "biennium ending  June 30, 2025"   -> FY2024, FY2025

    This is a convention, not something the expenditure dataset states about itself. It is
    recorded on every join that relies on it rather than applied silently, so a reader can
    reject the mapping without having to reverse-engineer it from the numbers.
    """
    year = int(year)   # re.groups() are strings; this silently type-errored on the first run
    if word.lower() == "beginning":
        return [year + 1, year + 2]
    return [year - 1, year]


def money(s: str) -> int | float:
    v = float(s.replace(",", ""))
    return int(v) if v == int(v) else v


def strip_margin(text: str) -> list[str]:
    """Drop the bill's left-margin line numbers, which extract as their own lines."""
    return [l for l in text.splitlines() if not MARGIN_NUMBER.fullmatch(l)]


# PAGE FURNITURE the PDF extraction injects at every page break: the drafting-office
# footer, the LC number, and the bill-number page header. It can land MID-WORD — 2025R1
# HB 3162 reads "there is appropri- NOTE: Matter in boldfaced type ... LC 3687 HB 3162
# ated to the Department of Education" — which defeats reflow()'s de-hyphenation and
# recorded the recipient as null in two bills (the other: 2023R1 HB 3274).
PAGE_FURNITURE = re.compile(
    r"NOTE:\s+Matter\s+in\s+boldfaced.*"
    r"|New\s+sections\s+are\s+in\s+boldfaced.*"
    r"|LC\s+\d{1,5}"
    # The Enrolled footer, "Enrolled Senate Bill 5506 (SB 5506-A) Page 9". It lands inside a
    # sentence as often as between two: 2023R1 SB 5506 section 76 reads "for the biennium
    # beginning / Enrolled Senate Bill 5506 (SB 5506-A) Page 9 / July 1, 2023", and with the
    # footer left in, the biennium of the appropriation was not found at all.
    r"|Enrolled\s+(?:House|Senate)\s+[A-Za-z ]+?\s+\d{1,4}\s+\([^)]*\)\s+Page\s+\d+"
    r"|(?:HB|SB|HJR|SJR|HCR|SCR|HJM|SJM|HR|SR)\s+\d{1,4}[A-Z]?")


def strip_page_furniture(lines: list[str]) -> list[str]:
    """Drop page-break furniture from the PARSING text only.

    Applied to reflow()'s input and never to the raw evidence lines: a verbatim source
    line must stay quotable against the snapshot's own bytes, page furniture included,
    or --check would go hunting for a cleaned-up string the snapshot does not contain.
    """
    return [l for l in lines if not PAGE_FURNITURE.fullmatch(l.strip())]


def reflow(lines: list[str]) -> str:
    """Rejoin PDF-wrapped prose so a recipient name survives a line break.

    De-hyphenation is applied ONLY at a lowercase-to-lowercase break, which is where PDF
    wrapping puts it. A hyphen followed by an uppercase letter or a digit is left alone —
    those are real compounds and identifiers, not wrap artifacts.
    """
    raw = "\n".join(lines)
    raw = re.sub(r"(?<=[a-z])-\n(?=[a-z])", "", raw)
    raw = re.sub(r"\n(?!SECTION|\(\d)", " ", raw)
    return re.sub(r"[ \t]{2,}", " ", raw)


def verbatim_for(amount_text: str, lines: list[str], item_no: int | None = None
                 ) -> tuple[str, bool]:
    """The unreflowed source line(s) containing this amount, and whether it was ambiguous.

    Returned untouched. A reviewer must be able to compare the extracted figure against
    the bill's own words, not against this script's cleaned-up version of them — the whole
    point is to make a misparse visible.
    """
    needle = amount_text.replace(" ", "")
    hits = [i for i, l in enumerate(lines) if needle in l.replace(" ", "")]
    if not hits:
        return "", True
    # Two items in one bill can carry the SAME amount — HB2018 grants $3,000,000 to both
    # Beaverton and another city. Taking the first occurrence then quotes the wrong item's
    # line: right figure, wrong evidence, which is worse than no evidence because it reads
    # as confirmation. Prefer the line that opens with this item's own number.
    i = hits[0]
    if item_no is not None and len(hits) > 1:
        numbered = [h for h in hits if lines[h].lstrip().startswith(f"({item_no})")]
        if numbered:
            return _with_continuation(numbered[0], lines), False
    return _with_continuation(i, lines), len(hits) > 1


def _with_continuation(i: int, lines: list[str]) -> str:
    """A wrapped sentence needs its continuation to be legible as evidence."""
    quote = lines[i].strip()
    if i + 1 < len(lines) and (quote.endswith("-") or not quote.endswith((".", ";", ":"))):
        quote += "\n" + lines[i + 1].strip()
    return quote


# `\d+[a-z]?`: a bill inserts "SECTION 121a." after section 121 and the two are separate
# sections with their own biennium and recipient. With `\d+\.` alone 121a was absorbed into
# 121 (2024R1 SB 5701), and a limitation or an amended restatement could ride in on the
# section before it (oregon-budget#85 review, finding 12).
SECTION_LABEL = r"SECTION\s+(\d+[a-z]?)\."
SECTION_SPLIT = re.compile(r"(?=SECTION\s+\d+[a-z]?\.)")

# A bill only has an ITEMIZATION where it says it does. This is the lead-in that announces
# one, and sub-items are read only from AFTER it, inside the same section.
# The window to the colon is 200 chars, measured not guessed: HB2018 reads "the following
# amounts for distribution to the following entities for the following infrastructure
# projects to support the development of housing:" — 115 characters, and an 80-char window
# silently dropped a genuine 20-item list. `[^.]` still terminates at the first sentence
# end, so this stays tight despite the length.
ITEMIZATION_LEADIN = re.compile(
    r"(following amounts|as follows|following programs|following manner|allocated as)"
    r"[^.]{0,200}:", re.I)

# Phrasing that marks a "(N)" as a STATUTORY SUBSECTION rather than a line item. A
# subsection is an independent provision — another appropriation, a spending cap, an
# expenditure limitation — and adding it to a sibling subsection is meaningless.
SUBSECTION_PROSE = re.compile(
    r"there is appropriated|the amount of|of the moneys|notwithstanding|shall expend|"
    r"may withhold|is established|not to exceed", re.I)


def split_sections(flowed: str) -> list[str]:
    """One bill is not one appropriation.

    Agency budget bills (the HB 5000 / SB 5500 series) carry several independent SECTIONs,
    each appropriating separately and each itemizing with its OWN numbering restarting at
    (1). Parsing the bill as a single list flattens them: two different "(1) Fish Division"
    rows collide, and sub-items from one section get reconciled against another section's
    total. That produced 34 MISMATCHes on the first full run — the reconciliation guard
    correctly refusing to publish a bill this parser had misread.

    Sections are the unit of appropriation, so they are the unit of reconciliation.
    """
    parts = [p for p in SECTION_SPLIT.split(flowed) if p.strip()]
    return parts or [flowed]


def recipients_by_section(seen: list[tuple]) -> list[dict]:
    """Every body the bill appropriates to, per biennium, in order of first appearance
    (oregon-budget#85, #86 review).

    `seen` is (section label, the names that section appropriates to, that section's
    appropriation figures as (amount, biennium) pairs, the biennium the section states when it
    has no figure). A BIENNIUM is None when the section states none, otherwise
    (text, fiscal years), e.g. ("beginning 2023", [2024, 2025]).

    There is one entry per (recipient, fiscal years). The biennium of an amount is the one its
    own section states, never the bill's first one: 2023R1 HB 5019 appropriates to the
    Department of Human Services only "for the biennium beginning July 1, 2023" although its
    first biennium is "ending June 30, 2023". An entry whose sections state no biennium has
    `biennium: None` and gets no join.

    A recipient's `stated_amounts` are the figures of the sections that name ONLY it. A section
    naming two or more recipients is `shared_sections` for each, and its figures go to NEITHER:
    the parsed text does not say how the amount divides, and giving each the first figure, or
    all of them, would be an allocation the bill does not state.
    """
    out: dict[tuple, dict] = {}
    for label, names, amounts, section_bien in seen:
        biens = list(dict.fromkeys(b for _, b in amounts)) or [section_bien]
        for name in names:
            for bien in biens:
                key = (name, tuple(bien[1]) if bien else None)
                e = out.setdefault(key, {
                    "name": name, "sections": [], "stated_amounts": [], "shared_sections": [],
                    "biennium": bien[0] if bien else None,
                    "biennium_fiscal_years": list(bien[1]) if bien else None})
                if label not in e["sections"]:
                    e["sections"].append(label)
                if len(names) > 1:
                    e["shared_sections"].append(label)
                else:
                    e["stated_amounts"] += [a for a, b in amounts if b == bien]
    return list(out.values())


def biennium_at(chunk: str, pos: int):
    """The biennium that governs the figure at `pos` in a section: the nearest one stated
    BEFORE it ("for the biennium beginning July 1, 2023, out of the General Fund, the amount
    of $N"), else the nearest after it. None when the section states none ("for the period
    beginning on the effective date of this 2022 Act and ending January 1, 2023" is a period,
    not a biennium). Returns (text, fiscal years)."""
    found = [(m.start(), m) for m in BIENNIUM.finditer(chunk)]
    before = [m for at, m in found if at < pos]
    m = before[-1] if before else (found[0][1] if found else None)
    if m is None:
        return None
    return (f"{m.group(1).lower()} {m.group(2)}", tuple(biennium_fiscal_years(*m.groups())))


def parse_bill(flowed: str, raw_lines: list[str]) -> dict:
    """Candidate appropriations from one bill. Structure only — no judgement."""
    fund = FUND.search(flowed)
    chunks = split_sections(flowed)
    has_sections = any(re.match(SECTION_LABEL, c) for c in chunks)

    sections = []
    seen = []                      # (section label, names, figures, biennium of the section)
    amended = []                   # sections that only restate an earlier Act's appropriation
    bien = None                    # the first biennium a section of the bill itself states
    adjustments = appropriation_adjustments = 0
    for n, chunk in enumerate(chunks, 1):
        label = re.match(SECTION_LABEL, chunk)
        amends = AMENDS_HEAD.match(chunk)
        if not amends:
            bien = bien or BIENNIUM.search(chunk)
            if ADJUSTMENT.search(chunk):
                adjustments += 1
                appropriation_adjustments += bool(APPROPRIATION_ADJUSTMENT.search(chunk))
        names = list(dict.fromkeys(m.group(1).strip()
                                   for m in APPROPRIATED_TO.finditer(chunk)))
        totals = []
        for m in AMOUNT_OF.finditer(chunk):
            quote, ambiguous = verbatim_for(m.group(0)[m.group(0).index("$"):], raw_lines)
            totals.append({"amount": money(m.group(1)), "source_line": quote,
                           "ambiguous_source": ambiguous,
                           "_biennium": biennium_at(chunk, m.start()),
                           "kind": ("limitation" if LIMITATION_AFTER.match(chunk, m.end())
                                    else "appropriation")})
            if totals[-1]["kind"] == "limitation":
                totals[-1]["words"] = limitation_words(chunk[m.end():])
        # ONLY read sub-items after an explicit itemization lead-in. Without this, "(1)"
        # and "(2)" statutory subsections were parsed as addends: HB3837's (1) IS the
        # appropriation and its (2) caps administration at $200,000 out of that same money;
        # HB5016 section 7's (1) and (2) are two separate appropriations, to the 83rd and
        # 84th Legislative Assemblies. Summing either pair is meaningless, and it produced
        # every remaining MISMATCH.
        lead = ITEMIZATION_LEADIN.search(chunk)
        items = []
        subsections = []
        for m in SUBITEM.finditer(chunk):
            quote, ambiguous = verbatim_for("$" + m.group(3), raw_lines, int(m.group(1)))
            # Dotted leaders are typographic filler in budget tables, not the purpose.
            purpose = re.sub(r"[.\s]{3,}", " ", m.group(2))
            purpose = re.sub(r"\s+", " ", purpose).strip(" ,;").removeprefix("For ").strip()
            if not purpose:
                # Amount-first phrasing: the recipient follows the figure, so read to the
                # end of the sentence instead. Without this the purpose column was blank
                # for every item in HB2018's 44-entry infrastructure list.
                tail = chunk[m.end():m.end() + 200].split("\n")[0]
                tail = re.split(r"(?<=[a-z0-9])\.\s", tail)[0]
                purpose = re.sub(r"\s+", " ", tail).strip(" .,;")
            entry = {"item": int(m.group(1)), "purpose": purpose,
                     "amount": money(m.group(3)), "source_line": quote,
                     "ambiguous_source": ambiguous}
            is_item = bool(lead) and m.start() >= lead.end() \
                and not SUBSECTION_PROSE.search(m.group(2))
            (items if is_item else subsections).append(entry)
        # A section CREDITS a recipient only if it appropriates: it carries an appropriation
        # figure, or no figure at all. One whose every figure is an expenditure limitation
        # only mentions the body (oregon-budget#85 review, finding 1).
        approp_totals = [t for t in totals if t["kind"] == "appropriation"]
        limits_only = ((bool(totals) and not approp_totals)
                       or (not approp_totals and bool(LIMITATION_SECTION.search(chunk))))
        # "adjustment": the section only raises or lowers an earlier amount ("is increased by the
        # following amounts"), and carries no appropriation figure of its own.
        kind = ("amends" if amends else "limitation" if limits_only else
                "adjustment" if not approp_totals and ADJUSTMENT.search(chunk)
                else "appropriation")
        # Text ahead of "SECTION 1." is the digest and the title, not law: a body named there
        # is a body the bill's SUMMARY mentions (2019R1 SB 894's digest, 2017R1 HB 2705's
        # "to measure amount").
        if has_sections and not label:
            names = []
        if names and amends:
            # The names are the EARLIER Act's recipients, kept so the bill's page can say so.
            amended.append({"section": label.group(1), "amends": " ".join(
                amends.group("amends").split()), "names": names})
        elif names and not limits_only:
            seen.append((label.group(1) if label else str(n), names,
                         [(t["amount"], t["_biennium"]) for t in totals
                          if t["kind"] == "appropriation"],
                         biennium_at(chunk, 0)))
        if totals or items or subsections:
            sections.append({"section": label.group(1) if label else str(n),
                             "kind": kind,
                             "amends": " ".join(amends.group("amends").split())
                             if amends else None,
                             "stated_totals": totals, "line_items": items,
                             "subsections": subsections,
                             "limitation_words": limitation_words(chunk),
                             # The biennium this section's own text states where its figures
                             # begin (the line items', where it itemizes): the nearest one
                             # stated before them, else the first after. None when it states
                             # none. An amending section states the EARLIER Act's.
                             "biennium": biennium_at(chunk, lead.end() if lead else 0)})

    recipients = recipients_by_section(seen)
    return {
        # The first body a section of THIS bill appropriates to (an amending or limitation-only
        # section does not count); null when there is none.
        "appropriated_to": recipients[0]["name"] if recipients else None,
        "fund": fund.group(1) if fund else None,
        "biennium": (f"{bien.group(1).lower()} {bien.group(2)}" if bien else None),
        "biennium_fiscal_years": (biennium_fiscal_years(*bien.groups()) if bien else None),
        "sections": sections,
        "recipients": recipients,
        "amended_sections": amended,
        "adjustment_sections": adjustments,
        "appropriation_adjustment_sections": appropriation_adjustments,
        "stated_totals": [t for s in sections for t in s["stated_totals"]],
        "line_items": [i for s in sections for i in s["line_items"]],
        "subsections": [x for s in sections for x in s["subsections"]],
        "distinct_amounts_in_text": len(AMOUNT.findall(flowed)),
        "blank_amounts": len(BLANK_AMOUNT.findall(flowed)),
        "blank_recipient": bool(BLANK_RECIPIENT.search(flowed)),
        "modifies_prior_appropriations": len(MODIFIES_PRIOR.findall(flowed)),
        "amends_prior_law": len(AMENDS_PRIOR.findall(flowed)),
        # Deduplicated in order of first appearance; a 6-item list naming one department
        # twice is two items to one recipient, not two recipients.
        "recipients_in_itemization": list(dict.fromkeys(
            m.strip() for m in RECIPIENT_ITEM.findall(flowed))),
    }


def reconcile(parsed: dict) -> dict:
    """Do the sub-items sum to the stated appropriation?

    Not a formality. It is simultaneously the double-count guard and the completeness
    proof: sub-items that sum to the total mean the itemization was parsed in full, and
    any other outcome means this bill must not be published as a set of figures.
    """
    per_section = []
    for s in parsed["sections"]:
        totals = [t["amount"] for t in s["stated_totals"]]
        items = [i["amount"] for i in s["line_items"]]
        e = {"section": s["section"]}
        if items and totals:
            e["items_sum"] = sum(items)
            e["reconciles"] = sum(items) in totals
            e["status"] = "reconciled" if e["reconciles"] else "MISMATCH"
        elif items:
            e["items_sum"] = sum(items)
            e["status"] = "items-without-stated-total"
        elif s["subsections"]:
            # Independent provisions, deliberately NOT summed. See SUBSECTION_PROSE.
            e["status"] = "subsections-not-itemized"
        else:
            e["status"] = ("single-appropriation" if len(totals) == 1
                           else "multiple-totals-no-itemization")
        per_section.append(e)

    r = {"sections": per_section}
    statuses = {e["status"] for e in per_section}
    if not per_section:
        # Distinguish "the bill states no amounts" from "the bill states amounts that are
        # BLANK". The second is an appropriation of an unspecified sum, and calling it
        # no-amounts would report unspecified as nothing.
        r["status"] = "amounts-left-blank" if parsed.get("blank_amounts") else "no-amounts"
    elif "MISMATCH" in statuses:
        bad = [e for e in per_section if e["status"] == "MISMATCH"]
        r["status"] = "MISMATCH"
        r["note"] = (f"{len(bad)} of {len(per_section)} section(s) do not reconcile: their "
                     f"sub-items sum to a figure matching no stated total in the same "
                     f"section. The itemization is incomplete or mis-parsed — NOT publishable.")
    elif statuses == {"reconciled"}:
        r["status"] = "reconciled"
    elif "reconciled" in statuses:
        r["status"] = "partly-reconciled"
    else:
        r["status"] = sorted(statuses)[0]
    return r


def _bills_words(words: list[str]) -> str:
    """The bill's own clause, quoted, for a limitation (second review, finding 5)."""
    return "The bill's own words: " + "; ".join(f"\u201c{w}\u201d" for w in words) + "."


def _tables(L: list, sec: dict, e: dict) -> None:
    """The two tables for one section, kept SEPARATE on purpose.

    The stated appropriation and its line items are the same money described twice. Any
    layout that invites adding them together reintroduces the double-count this whole
    reconciliation exists to catch, so they never share a table.
    """
    # An expenditure limitation is NOT an appropriation (oregon-budget#85 review, finding 1):
    # shown apart, labelled, and in the bill's own words (the verbatim line).
    approp = [t for t in sec["stated_totals"] if t.get("kind", "appropriation") == "appropriation"]
    limits = [t for t in sec["stated_totals"] if t.get("kind") == "limitation"]
    if approp:
        L.append("**Stated appropriation**")
        L.append("")
        L.append("| Amount | Verbatim source line |")
        L.append("|---:|---|")
        for t in approp:
            q = t["source_line"].replace("\n", " ").replace("|", "\\|")
            flag = " ⚠ this amount appears more than once in the bill" if t["ambiguous_source"] else ""
            L.append(f"| ${t['amount']:,} | {q}{flag} |")
        L.append("")
    if limits:
        words = list(dict.fromkeys(t["words"] for t in limits if t.get("words")))
        L.append("**Expenditure limitation — not an appropriation.** "
                 + (_bills_words(words) if words else
                    "The section's words are in the verbatim source line beside each amount.")
                 + " It appropriates no money, and the figure is counted in no recipient's "
                   "total.")
        L.append("")
        L.append("| Amount | Verbatim source line |")
        L.append("|---:|---|")
        for t in limits:
            q = t["source_line"].replace("\n", " ").replace("|", "\\|")
            flag = " ⚠ this amount appears more than once in the bill" if t["ambiguous_source"] else ""
            L.append(f"| ${t['amount']:,} | {q}{flag} |")
        L.append("")
    if sec["line_items"]:
        if sec.get("kind") == "limitation":
            L.append("These line items are expenditure limitations, not appropriations. "
                     + (_bills_words([sec["limitation_words"]]) if sec.get("limitation_words")
                        else "See the section's own words in the verbatim source lines."))
            L.append("")
        L.append("**Line items**")
        L.append("")
        L.append("| # | Purpose (parsed) | Amount | Verbatim source line |")
        L.append("|---|---|---:|---|")
        for it in sec["line_items"]:
            q = it["source_line"].replace("\n", " ").replace("|", "\\|")
            flag = " ⚠" if it["ambiguous_source"] else ""
            L.append(f"| {it['item']} | {it['purpose']} | ${it['amount']:,} | {q}{flag} |")
        L.append("")
        if e.get("items_sum") is not None:
            what = "expenditure limitation" if sec.get("kind") == "limitation" \
                else "appropriation"
            verdict = (f"and that matches the stated {what} above"
                       if e.get("reconciles") else
                       f"which matches NO stated {what} in this section")
            L.append(f"Line items sum to **${e['items_sum']:,}** — {verdict}.")
            L.append("")
    if sec.get("subsections") and sec.get("kind") == "limitation":
        L.append("**Amounts in this section are expenditure limitations, not appropriations.** "
                 + (_bills_words([sec["limitation_words"]]) if sec.get("limitation_words")
                    else "See the section's own words in the verbatim source lines.")
                 + " They are counted in no recipient's total and must never be summed with an "
                   "appropriation or with each other.")
        L.append("")
        L.append("| Subsection | Text (parsed) | Amount | Verbatim source line |")
        L.append("|---|---|---:|---|")
        for it in sec["subsections"]:
            q = it["source_line"].replace("\n", " ").replace("|", "\\|")
            L.append(f"| ({it['item']}) | {it['purpose']} | ${it['amount']:,} | {q} |")
        L.append("")
    elif sec.get("subsections"):
        L.append("**Other amounts in this section** — separate statutory provisions "
                 "(a further appropriation, a spending cap, an expenditure limitation). "
                 "They are **not** components of the appropriation above and must never "
                 "be summed with it or with each other.")
        L.append("")
        L.append("| Subsection | Text (parsed) | Amount | Verbatim source line |")
        L.append("|---|---|---:|---|")
        for it in sec["subsections"]:
            q = it["source_line"].replace("\n", " ").replace("|", "\\|")
            L.append(f"| ({it['item']}) | {it['purpose']} | ${it['amount']:,} | {q} |")
        L.append("")


def build_doc(measure: dict, parsed: dict, rec: dict, sibling_sha: str, today: str,
              closed_sessions=None) -> str:
    if closed_sessions is None:
        closed_sessions = load_closed_sessions()
    mid = measure["id"]
    doc_id = f"appropriations-{mid.replace('measure-', '')}"
    fm = {
        "schema_version": 1, "corpus": "oregon-budget", "jurisdiction": "oregon",
        "id": doc_id,
        "title": f"Appropriations in {measure['citation']}",
        "doc_type": "dataset_doc",
        "citation": measure["citation"],
        "issuing_body": "Oregon State Legislature",
        "source_url": measure["source_url"],
        "source_format": "pdf",
        "snapshot_policy": "hash-only",
        "status": "current",
        "content_mode": "summary",
        "last_verified": "",  # rule 6: only corpus-verify writes this
        "verified_by": "",
        "maintainer": MAINTAINER,
        # FALSE UNTIL A HUMAN SAYS OTHERWISE. Every figure below was read out of prose by
        # a regex; none of it is servable as fact until someone has compared it to the
        # quoted source line. src/check_appropriations.py enforces this.
        "human_reviewed": False,
        "relationships": {"implements": [], "implemented_by": [],
                          "references_external": [measure["citation"]],
                          "related": [], "supersedes": []},
        "tags": ["oregon-budget", "appropriations", measure["session"].lower(),
                 "unreviewed"],
        "sibling_corpus": SIBLING_ID,
        "sibling_document_id": mid,
        "sibling_snapshot_id": measure["snapshot_id"],
        "sibling_source_sha256": sibling_sha,
        # Whether the bill got an Enrolled text version, copied from the sibling's measure
        # document (oregon-budget#84): true / false (no Enrolled document on file, in a
        # session listed in _meta/closed-sessions.yml) / null (unknown: see
        # `enrollment_unknown_reason`).
        # `--check --sibling` fails a document whose value disagrees with the sibling, and
        # build_joins.py builds a join only where this is true.
        "enrolled": enrollment(measure.get("versions"),
                               measure["session"] in closed_sessions),
        "bill_text_versions_available": measure.get("versions"),
        "extraction_status": rec["status"],
        "appropriated_to": parsed["appropriated_to"],
        "fund": parsed["fund"],
        "biennium": parsed["biennium"],
        "biennium_fiscal_years": parsed["biennium_fiscal_years"],
        "blank_amounts": parsed.get("blank_amounts", 0),
        "blank_recipient": parsed.get("blank_recipient", False),
        "modifies_prior_appropriations": parsed.get("modifies_prior_appropriations", 0),
        "amends_prior_law": parsed.get("amends_prior_law", 0),
        "recipients_in_itemization": parsed.get("recipients_in_itemization", []),
        # EVERY body the text appropriates to, with the sections that name it and the stated
        # totals of the sections that name ONLY it (oregon-budget#85). `appropriated_to`
        # above stays the first of them. build_joins.py builds one join per recipient from
        # this, and says so where the bill states no per-recipient amount.
        "appropriation_recipients": parsed.get("recipients", []),
        # Sections that open "Section N, chapter M, Oregon Laws YYYY, is amended to read": they
        # restate an EARLIER Act's appropriation, so the bill appropriates nothing new by them
        # and they credit no recipient (oregon-budget#85 review, finding 3). The bodies they
        # name are kept here, not in `appropriation_recipients`.
        "amended_sections": parsed.get("amended_sections", []),
        # Which sections that carry figures are NOT appropriations, by kind: "amends" (restates
        # an earlier Act), "limitation" (an expenditure limitation) or "adjustment" (raises or
        # lowers an earlier amount). Absent from the map = an appropriation section. Read by
        # the line-items export, so a line item says what kind of section it sits in.
        "non_appropriation_sections": {
            sec["section"]: sec["kind"] for sec in parsed["sections"]
            if sec.get("kind", "appropriation") != "appropriation"},
        # The biennium each section with figures states in its own text ("beginning 2023"), or
        # null when it states none: what the line-items export gives a row, not the bill's
        # first biennium (second review, finding 4).
        "section_bienniums": {sec["section"]: (sec["biennium"][0] if sec.get("biennium")
                                               else None) for sec in parsed["sections"]},
        # Sections this extractor does NOT read ("the General Fund appropriation made to X ...
        # is increased by $N"), counted so the gap is measurable (review, finding 4).
        "adjustment_sections": parsed.get("adjustment_sections", 0),
        "appropriation_adjustment_sections": parsed.get("appropriation_adjustment_sections", 0),
    }
    if fm["enrolled"] is None:
        # Present ONLY when unknown, so build_joins (offline) can report the reason.
        fm["enrollment_unknown_reason"] = (
            UNKNOWN_NO_LIST if not measure.get("versions") else UNKNOWN_OPEN_SESSION)

    L = []
    L.append(f"> **{DISCLAIMER} — UNREVIEWED MACHINE EXTRACTION.** Every figure on this")
    L.append("> page was read out of bill prose by a parser and has **not** been checked by")
    L.append("> a person. It is not the text of any bill and must not be quoted as an")
    L.append(f"> appropriation. The authoritative text is `{measure['source_url']}`.")
    L.append("")
    enrolled = fm["enrolled"]
    versions = ", ".join(measure.get("versions") or []) or "none listed"
    if enrolled is False:
        L.append(f"> **NO ENROLLED DOCUMENT ON FILE.** {NO_ENROLLED_FACT} {MIRROR_SCOPE}, "
                 f"so this page does not say how far the bill got, only that no Enrolled "
                 f"document is on file. {ENROLLED_MEANS} {NO_JOIN_BECAUSE} The figures "
                 f"below are read from the mirrored text `{measure['snapshot_id']}`.")
        L.append("")
    elif enrolled is None:
        if fm["enrollment_unknown_reason"] == UNKNOWN_NO_LIST:
            why = ("The legislature mirror gives no list of documents on file for this "
                   "measure, so whether an Enrolled document exists is not known here.")
        else:
            why = (f"Session {measure['session']} is not listed in "
                   f"`_meta/closed-sessions.yml` (reason: {UNKNOWN_OPEN_SESSION}), so the "
                   f"mirror of it is not confirmed final and an absent Enrolled document "
                   f"would show nothing yet.")
        L.append(f"> **ENROLLMENT NOT KNOWN.** {why} No join to agency spending is built "
                 f"for it.")
        L.append("")
    L.append(f"# Appropriations in {measure['citation']}")
    L.append("")
    L.append("## At a glance")
    L.append("")
    if enrolled is True:
        L.append(f"{measure['title']}")
    elif enrolled is False:
        L.append(f"{NO_ENROLLED_FACT} Documents on file (the mirror keeps only Introduced "
                 f"and Enrolled): {versions}. The figures on this page are read from the "
                 f"mirrored text; nothing here says the bill passed.")
        L.append("")
        L.append(f"The measure's title as mirrored: \u201c{measure['title']}\u201d")
    else:
        L.append(f"Whether an Enrolled document exists for this measure is not known "
                 f"(reason: {fm['enrollment_unknown_reason']}). The figures on this page are "
                 f"read from the text the mirror captured and are not a statement that the "
                 f"bill passed.")
        L.append("")
        L.append(f"The measure's title as mirrored: \u201c{measure['title']}\u201d")
    L.append("")
    bits = []
    recips = parsed.get("recipients") or []
    distinct = list(dict.fromkeys(r["name"] for r in recips))
    if parsed["appropriated_to"] and len(distinct) > 1:
        # Not "appropriated to X": that would put the whole bill under the first recipient,
        # which is what oregon-budget#85 found.
        bits.append(f"first of {len(distinct)} recipients named: **{parsed['appropriated_to']}**")
    elif parsed["appropriated_to"]:
        bits.append(f"appropriated to **{parsed['appropriated_to']}**" if enrolled is True
                    else f"recipient parsed from the captured text: "
                         f"**{parsed['appropriated_to']}**")
    if parsed["fund"]:
        bits.append(f"out of the **{parsed['fund']}**")
    stated = list(dict.fromkeys((r["biennium"], tuple(r["biennium_fiscal_years"]))
                                for r in recips if r.get("biennium_fiscal_years")))
    if len(stated) > 1:
        # The bill's sections state more than one biennium: naming one would be the bill's
        # first, which is not what each section says (oregon-budget#85 review, finding 2).
        bits.append("its sections state more than one biennium: " + "; ".join(
            f"**{b}** (fiscal years {fy[0]}\u2013{fy[1]})" for b, fy in stated))
    elif parsed["biennium"]:
        fy = parsed["biennium_fiscal_years"]
        bits.append(f"for the biennium **{parsed['biennium']}** (fiscal years "
                    f"{fy[0]}\u2013{fy[1]})")
    if bits:
        L.append("Parsed context: " + ", ".join(bits) + ".")
        L.append("")
    detail = {"MISMATCH": rec.get("note", ""),
              "reconciled": "Every itemized section sums to its own stated appropriation.",
              "partly-reconciled": "Some sections reconcile; others state an amount with "
                                   "no itemization to check it against.",
              }.get(rec["status"], "No itemization to reconcile against.")
    L.append(f"Extraction status: **{rec['status']}**. {detail}")
    if len(distinct) > 1:
        L.append("")
        # Claims only what was read (second review, finding 3): the bill may name others in
        # sections this page does not read (adjustments: "is increased by"), so "this bill
        # names N recipients" would be a completeness claim the parser cannot back.
        where = "; ".join(
            f"**{r['name']}** (section{'s' if len(r['sections']) > 1 else ''} "
            f"{', '.join(r['sections'])}"
            + (f", biennium {r['biennium']}" if r.get("biennium") else
               ", no biennium stated" if "biennium" in r else "") + ")" for r in recips)
        adj = parsed.get("adjustment_sections", 0)
        L.append(f"{'' if enrolled is True else 'In the mirrored text, '}"
                 f"{len(distinct)} recipients are named in the appropriation sections this "
                 f"page reads: {where}. Adjustment sections (\"is increased by\" / \"is "
                 f"decreased by\") are not read: {adj} on this bill. Each section below says "
                 f"which recipient it names. Where one section names more than one "
                 f"recipient, the parsed text does not divide its amounts between them.")
    if len(parsed["sections"]) > 1:
        L.append("")
        # Only an Enrolled document lets the corpus say the bill appropriates; for any other
        # state it describes the captured text (oregon-budget#84 review A2).
        lead = ("This bill appropriates in" if enrolled is True
                else "The mirrored text has dollar amounts in")
        L.append(f"{lead} **{len(parsed['sections'])} separate "
                 f"sections**. Each is reconciled on its own: item numbering restarts per "
                 f"section, so amounts must never be pooled across them.")
    L.append("")
    L.append("The full text of this bill lives in the "
             f"`{SIBLING_ID}` corpus as `{mid}` and is referenced, not copied.")
    L.append("")

    by_section = {e["section"]: e for e in rec["sections"]}
    for sec in parsed["sections"]:
        e = by_section.get(sec["section"], {})
        # Every section gets its heading, even a bill's only one: the line-items export reads
        # the section a table sits under (oregon-budget#85 review, finding 5).
        L.append(f"## Section {sec['section']} — {e.get('status','')}")
        L.append("")
        named = list(dict.fromkeys(r["name"] for r in recips
                                   if sec["section"] in r["sections"]))
        if len(named) == 1:
            L.append(f"Recipient named in this section: **{named[0]}**.")
            L.append("")
        elif named:
            L.append("Recipients named in this section: "
                     + "; ".join(f"**{n}**" for n in named)
                     + ". The parsed text does not divide the amounts below between "
                       "them.")
            L.append("")
        if sec.get("amends"):
            L.append(f"This section opens \"{sec['amends']}\": it restates an earlier Act's "
                     f"section, so what it says is that Act's appropriation, not an "
                     f"appropriation by this bill. Its recipient, amounts and biennium are "
                     f"counted for no recipient of this bill.")
            L.append("")
        elif sec.get("kind") == "adjustment":
            L.append("This section raises or lowers an earlier appropriation or limitation "
                     "(\"is increased by\" / \"is decreased by\"). The amounts below are "
                     "adjustments to an amount another Act set, not an appropriation by this "
                     "bill, and are counted for no recipient.")
            L.append("")
        _tables(L, sec, e)

    L.append("## Curator notes")
    L.append("")
    if parsed.get("blank_recipient"):
        L.append("**This bill leaves the RECIPIENT blank** — the text reads \"appropriated "
                 "to ______\". It is a budget-bill template whose agency has not been "
                 "filled in yet. No agency could be extracted because the bill names none; "
                 "this is not an extraction failure.")
        L.append("")
    mods = parsed.get("modifies_prior_appropriations", 0)
    amends = parsed.get("amends_prior_law", 0)
    if (mods or amends) and not parsed.get("appropriated_to"):
        what = " and ".join(filter(None, [
            f"{mods} increase/decrease clause(s)" if mods else "",
            f"{amends} section(s) amending a prior chapter" if amends else ""]))
        lead = ("This bill MODIFIES prior session laws" if enrolled is True
                else "The mirrored text would MODIFY prior session laws")
        L.append(f"**{lead}** — {what}. The recipient of "
                 "each amount lives in the amended chapter, not in this bill's own text, "
                 "so `appropriated_to` is accurately null: no agency name could be "
                 "extracted because this bill's appropriation sentences name none.")
        L.append("")
    if parsed.get("recipients_in_itemization"):
        names = ", ".join(f"**{n}**" for n in parsed["recipients_in_itemization"])
        lead = ("This bill appropriates to MULTIPLE recipients in one itemization"
                if enrolled is True
                else "The mirrored text names MULTIPLE recipients in one itemization")
        L.append(f"**{lead}** — "
                 f"{names}. A single `appropriated_to` field cannot carry that without "
                 "attributing the whole bill to one of them, so it is left null and the "
                 "recipients are listed here. Per-recipient joins are future work; an "
                 "honest none beats a wrong one.")
        L.append("")
    if parsed.get("blank_amounts"):
        if enrolled is True:
            L.append(f"**This bill contains {parsed['blank_amounts']} appropriation(s) with "
                     f"the dollar figure LEFT BLANK** — the text reads \"the amount of $\" "
                     f"with no number. Those are appropriations whose sum is unspecified in "
                     f"this version of the bill, not appropriations of zero, and they are "
                     f"counted here rather than in the tables above because there is no "
                     f"figure to report.")
        else:
            L.append(f"**The mirrored text contains {parsed['blank_amounts']} amount(s) "
                     f"LEFT BLANK** — the text reads \"the amount of $\" with no number. "
                     f"A blank is an unspecified sum, not zero, and these are counted here "
                     f"rather than in the tables above because there is no figure to "
                     f"report.")
        L.append("")
    L.append("Summing every dollar figure in an appropriation bill **double-counts**: a "
             "bill states an appropriation and then itemizes the same money. The stated "
             "appropriation and the line items are separate tables above for exactly that "
             "reason, and must never be added together.")
    L.append("")
    L.append("The 'purpose' column is a parser's reading of the surrounding prose, not the "
             "bill's own words. The verbatim source line beside it is the bill's own "
             "words, and is the column to trust.")
    L.append("")
    return f"---\n{yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=100)}---\n\n" \
           + "\n".join(L)


def load_measures(sibling: Path, session: str) -> list[dict]:
    out = []
    for p in sorted((sibling / "measures" / session).glob("*.md")):
        if p.name.startswith("_"):
            continue
        fm = yaml.safe_load(p.read_text().split("---\n", 2)[1])
        catch = (fm.get("catch_line") or "") + " " + (fm.get("title") or "")
        if "appropriat" not in catch.lower():
            continue
        out.append({"id": fm["id"], "citation": fm["citation"], "title": fm.get("title", ""),
                    "source_url": fm.get("source_url", ""),
                    "snapshot_id": fm.get("snapshot_id"), "session": session,
                "versions": fm.get("bill_text_versions_available"),
                    "sha256": fm.get("source_sha256", "")})
    return out


QUOTE_CELL = re.compile(r"^\|.*?\|\s*\$[\d,]+\s*\|(.+)\|\s*$|^\|\s*\$[\d,]+\s*\|(.+)\|\s*$")


def enrollment_problem(fm: dict, sibling: Path, closed=None) -> str | None:
    """Does this document's `enrolled` (and the version list it was read from) still match
    the sibling's measure document? None when it does.

    build_joins.py trusts the document's `enrolled` -- it runs offline, with no sibling --
    so this is the check that keeps that trust honest (oregon-budget#84). A document saying
    "no Enrolled document" for a bill that has since gained one would leave a real bill
    without its join; the opposite would keep a join on a bill with no Enrolled document.
    """
    if closed is None:
        closed = load_closed_sessions()
    session = fm["id"].split("-")[1].upper()
    mp = sibling / "measures" / session / f"{fm.get('sibling_document_id')}.md"
    if not mp.is_file():
        return (f"sibling measure document {mp.relative_to(sibling)} is gone, so `enrolled: "
                f"{fm.get('enrolled')}` cannot be confirmed")
    versions = yaml.safe_load(mp.read_text().split("---\n", 2)[1]).get(
        "bill_text_versions_available")
    expected = enrollment(versions, session in closed)
    if fm.get("enrolled") is not expected:
        return (f"`enrolled: {fm.get('enrolled')}` but the sibling's "
                f"bill_text_versions_available is {versions} and session {session} is "
                f"{'' if session in closed else 'not '}listed in _meta/closed-sessions.yml "
                f"(expected enrolled: {expected})")
    if fm.get("bill_text_versions_available") != versions:
        return (f"bill_text_versions_available {fm.get('bill_text_versions_available')} "
                f"differs from the sibling's {versions}")
    return None


def check(sibling: Path) -> int:
    """Does every quoted line still appear, verbatim, in the sibling's snapshot?

    The bill text is REFERENCED, not copied, so this corpus holds no bytes it can check
    itself against — the quotations here are only as good as their link to the sibling.
    Without this, an extracted figure and its "verbatim source line" are just two strings
    in a file, and a snapshot re-fetched from a revised PDF upstream would leave the
    quotation silently describing text that no longer exists.

    A MISSING SIBLING IS A LOUD SKIP, NOT A PASS. Reporting "0 failures" when nothing was
    compared is the failure mode this platform keeps finding in its own CI.
    """
    docs = sorted(OUT.glob("*.md"))
    if not docs:
        print(f"no documents in {OUT.relative_to(ROOT)}/", file=sys.stderr)
        return 1
    if not (sibling / "_meta" / "snapshots").is_dir():
        print(f"SKIPPED: no sibling checkout at {sibling}. {len(docs)} document(s) were "
              f"NOT verified — this is not a pass. Pass --sibling <path to "
              f"oregon-legislature>.", file=sys.stderr)
        return 2

    checked = quotes = bad = drifted = 0
    closed = load_closed_sessions()
    for session, basis in sorted(closed.items()):
        now = session_basis(sibling, session)
        if (basis or {}) != now:
            print(f"  FAIL _meta/closed-sessions.yml: session {session} records {basis} but "
                  f"the sibling now says {now}; re-review the listing (`--closed-session-"
                  f"basis` prints the current basis)")
            bad += 1
    for p in docs:
        raw = p.read_text()
        fm = yaml.safe_load(raw.split("---\n", 2)[1])
        snap = sibling / "_meta" / "snapshots" / f"{fm['sibling_snapshot_id']}.txt"
        if not snap.is_file():
            print(f"  FAIL {p.name}: sibling snapshot {fm['sibling_snapshot_id']}.txt is gone")
            bad += 1
            continue
        checked += 1
        problem = enrollment_problem(fm, sibling, closed)
        if problem:
            print(f"  FAIL {p.name}: {problem}")
            bad += 1
        if hashlib.sha256(snap.read_bytes()).hexdigest() != fm.get("sibling_source_sha256"):
            print(f"  DRIFT {p.name}: the sibling's snapshot has changed since extraction — "
                  f"re-run the extractor; the quotations below may describe text that no "
                  f"longer exists")
            drifted += 1
        # Compare on collapsed whitespace: the quote is verbatim, but markdown table cells
        # join wrapped lines with a space, and PDF text carries runs of spaces.
        hay = re.sub(r"\s+", " ", snap.read_text(errors="replace"))
        for line in raw.splitlines():
            m = QUOTE_CELL.match(line)
            if not m:
                continue
            cell = (m.group(1) or m.group(2) or "").strip()
            cell = cell.replace("\\|", "|").split(" ⚠")[0].strip()
            if not cell:
                continue
            quotes += 1
            if re.sub(r"\s+", " ", cell) not in hay:
                print(f"  FAIL {p.name}: quoted line not found in the snapshot:\n"
                      f"        {cell[:110]}")
                bad += 1

    print(f"\n{checked} document(s), {quotes} quoted line(s) verified against "
          f"{sibling.name}")
    if drifted:
        print(f"  {drifted} document(s) reference a snapshot that has since changed")
    print("every quotation traces to the sibling's committed bytes, and every `enrolled` "
          "agrees with the sibling's document list and _meta/closed-sessions.yml" if not bad
          else f"  {bad} problem(s)")
    return 1 if (bad or drifted) else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sibling", default="../oregon-legislature")
    ap.add_argument("--session", default="2025R1")
    ap.add_argument("--limit", type=int, default=0, help="stop after N bills (for a dry run)")
    ap.add_argument("--check", action="store_true",
                    help="re-verify every quoted line against the sibling; write nothing")
    ap.add_argument("--closed-session-basis", action="store_true",
                    help="print, for every session the sibling mirrors, the basis to record "
                         "in _meta/closed-sessions.yml (retrieved date and latest "
                         "measure_modified_date, computed from the sibling); write nothing")
    args = ap.parse_args()

    if args.closed_session_basis:
        sib = Path(args.sibling).resolve()
        sessions = sorted(d.name for d in (sib / "measures").iterdir() if d.is_dir())
        print(yaml.safe_dump({"sessions": {k: session_basis(sib, k) for k in sessions}},
                             sort_keys=True), end="")
        return 0

    if args.check:
        return check(Path(args.sibling).resolve())

    sibling = Path(args.sibling).resolve()
    if not (sibling / "measures").is_dir():
        print(f"no measures/ under {sibling} — this stage READS the sibling corpus rather "
              f"than copying its bill text. Pass --sibling <path to oregon-legislature>.",
              file=sys.stderr)
        return 2

    from datetime import datetime, timezone
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    measures = load_measures(sibling, args.session)
    if args.limit:
        measures = measures[:args.limit]
    OUT.mkdir(exist_ok=True)

    stats, written, skipped = {}, 0, []
    for meas in measures:
        snap = sibling / "_meta" / "snapshots" / f"{meas['snapshot_id']}.txt"
        if not snap.is_file():
            skipped.append((meas["id"], "no committed .txt in the sibling"))
            continue
        raw_lines = strip_margin(snap.read_text(errors="replace"))
        parsed = parse_bill(reflow(strip_page_furniture(raw_lines)), raw_lines)
        if not parsed["stated_totals"] and not parsed["line_items"]:
            # A bill whose ONLY amounts are blank still appropriates money — the sums are
            # simply not filled in yet. Skipping it as "no dollar amounts found" would make
            # the corpus silent about an appropriation bill that exists, and would report
            # UNSPECIFIED as NOTHING. 2019R1 HB2020 is the case: two blank amounts, zero
            # figures, and it vanished entirely from the first pass.
            if not parsed.get("blank_amounts"):
                skipped.append((meas["id"], "no dollar amounts found"))
                stats["no-amounts"] = stats.get("no-amounts", 0) + 1
                continue
        rec = reconcile(parsed)
        stats[rec["status"]] = stats.get(rec["status"], 0) + 1
        sha = hashlib.sha256(snap.read_bytes()).hexdigest()
        doc = build_doc(meas, parsed, rec, sha, today)
        doc_id = f"appropriations-{meas['id'].replace('measure-', '')}"
        (OUT / f"{doc_id}.md").write_text(doc)
        written += 1

    print(f"{written} appropriation document(s) -> {OUT.relative_to(ROOT)}/")
    for k, v in sorted(stats.items(), key=lambda kv: -kv[1]):
        print(f"  {k:<32} {v}")
    if skipped:
        print(f"  skipped: {len(skipped)}")
        for mid, why in skipped[:5]:
            print(f"    {mid}: {why}")
    print("\nEVERY document is human_reviewed: false. Nothing here is servable as fact "
          "until a person has checked the figures against the quoted source lines.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
