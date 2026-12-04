#!/usr/bin/env python3
"""Build the two story-facing exports the oregon-stories charts consume.

  python3 src/build_story_exports.py           # write both _meta exports
  python3 src/build_story_exports.py --check   # exit 1 if either is stale (CI)

WHY THESE EXIST. No dollar figure in this corpus reaches any published artifact —
corpus-index.json carries titles, the graph carries edges, and the numbers live in
document frontmatter and generated tables. A stories-side chart therefore had the
choice of 544 raw-markdown fetches or a live SODA query per build; both are the wrong
tool. These exports are the corpus answering the two questions the operator chose to
chart (2026-08-03), from the same local sources the documents themselves are built
from, with the corpus's own caveats embedded IN the artifact rather than hoped for at
the far end.

_meta/line-items.json — every row of every bill's "Line items" table (the
`| # | Purpose (parsed) | Amount | Verbatim source line |` tables): 18 sessions of
legislature-named recipients and amounts. THE DOUBLE-COUNT RULE RIDES ALONG: line
items and stated totals overlap differently per `extraction_status`, so rows carry
their bill's status and the artifact's own note says never to sum across statuses.
`human_reviewed: false` everywhere — the parse beside each verbatim line is machine
work (the corpus keeps the verbatim line precisely so a reader can check, e.g. the
2019 sb678 row where "$1.2 million" parsed as $1 — status MISMATCH, which is the
system catching it).

_meta/vendor-concentration.json — per agency × fiscal year: total spend, distinct
payees, and the share absorbed by the top 20 payees, computed with duckdb over the
committed Parquet mirror (the same bytes the expenditure documents hash). The
UNDERSTATEMENT caveat is embedded: vendor strings are not de-duplicated upstream
("ACME INC" vs "ACME, INC."), so every concentration figure here is a floor.

A NOTE FOR THE SEMANTIC-CURIOUS (measured 2026-08-03, recorded here because this file
is where budget story data lives): doc-level embeddings over this corpus have a
0.82–0.85 cosine baseline (generated-table boilerplate) and cross-agency neighbors are
dominated by drafting boilerplate — semantic similarity is an MCP retrieval
affordance here, not a story. The one promising future surface is line-item-grain
embeddings over the 1,811 purpose texts this export now isolates.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
BILLS = REPO / "bills"
JOINS = REPO / "joins"
PARQUET_GLOB = str(REPO / "data" / "expenditures" / "*.parquet")
OUT_ITEMS = REPO / "_meta" / "line-items.json"
OUT_VENDOR = REPO / "_meta" / "vendor-concentration.json"

ROW = re.compile(r"^\|\s*(\d+)\s*\|(.*?)\|(.*?)\|(.*?)\|\s*$")
AMOUNT = re.compile(r"^\$?([\d,]+)$")


def _fm(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1]) or {}


SECTION_HEADING = re.compile(r"^## Section (\S+) \u2014 ")

KIND_REASON = {
    "amends": "the section restates an earlier Act's section (\"... is amended to read\"); "
              "it appropriates nothing new",
    "limitation": "the section establishes expenditure limitations, not an appropriation "
                  "(the bill's own words for them are quoted on the bill's page, under "
                  "this section)",
    "adjustment": "the section raises or lowers an earlier appropriation or limitation "
                  "(\"is increased by\" / \"is decreased by\"); it is not read as an "
                  "appropriation",
}


def section_recipient(fm: dict, section) -> tuple:
    """(recipient or None, reason or None, every recipient the section names, the section's
    kind) for a line item sitting in `section` of the bill whose frontmatter is `fm`.

    The recipient is the one body the section's own "there is appropriated to <body>" names.
    None, with a reason, when the section is not an appropriation (an amending, limitation or
    adjustment section), when it names several bodies, or when it names none this corpus
    reads. A document written before the sections were recorded gets the bill's recipient
    only if the bill names exactly one."""
    kind = (fm.get("non_appropriation_sections") or {}).get(section, "appropriation")
    recs = fm.get("appropriation_recipients") or []
    names = list(dict.fromkeys(r["name"] for r in recs if section in (r.get("sections") or [])))
    if kind != "appropriation":
        return None, KIND_REASON[kind], names, kind
    if len(names) == 1:
        return names[0], None, names, kind
    if names:
        return None, ("the section names more than one recipient (" + "; ".join(names)
                      + ") and the parsed text does not divide its amounts between them"), \
            names, kind
    return None, ("the section names no recipient this corpus reads (no \"there is "
                  "appropriated to <body>\" sentence in it)"), names, kind


def section_biennium(fm: dict, section) -> tuple:
    """(biennium, reason) for a line item sitting in `section`: the biennium that section's own
    text states, which is not the bill's first one (2023R1 SB 5506 section 319 amends an
    appropriation "for the biennium ending June 30, 2023" in a bill whose own sections say
    "beginning July 1, 2023"). None, with a reason, where the section states none. A document
    written before the sections' bienniums were recorded keeps the bill's."""
    stated = fm.get("section_bienniums")
    if stated is None:
        return fm.get("biennium"), None
    if stated.get(section):
        return stated[section], None
    return None, "the section states no biennium (\"for the biennium beginning/ending ...\")"


def build_line_items() -> dict:
    items, by_status = [], {}
    bills_with = 0
    for p in sorted(BILLS.glob("*.md")):
        fm = _fm(p)
        text = p.read_text(encoding="utf-8")
        rows = []
        in_table = False
        section = None
        for line in text.splitlines():
            h = SECTION_HEADING.match(line)
            if h:
                section = h.group(1)
            if line.startswith("| # |"):
                in_table = True
                continue
            if in_table:
                if line.startswith("|---"):
                    continue
                m = ROW.match(line)
                if not m:
                    in_table = False
                    continue
                purpose = m.group(2).strip()
                amount_raw = m.group(3).strip()
                verbatim = m.group(4).strip()
                am = AMOUNT.match(amount_raw.replace(" ", ""))
                rows.append({
                    "section": section,
                    "n": int(m.group(1)),
                    "purpose": purpose,
                    "amount_text": amount_raw,
                    # null when the cell is not a clean dollar figure — never guessed
                    "amount_usd": int(am.group(1).replace(",", "")) if am else None,
                    "verbatim": verbatim,
                })
        if not rows:
            continue
        bills_with += 1
        session = p.stem.split("-")[1]  # appropriations-<session>-<bill>
        status = fm.get("extraction_status", "unknown")
        by_status[status] = by_status.get(status, 0) + len(rows)
        for r in rows:
            recipient, reason, named, kind = section_recipient(fm, r["section"])
            biennium, biennium_reason = section_biennium(fm, r["section"])
            items.append({
                "bill_id": fm.get("id", p.stem),
                "session": session,
                # The biennium the row's OWN section states (null with `biennium_reason` where
                # it states none), not the bill's first one (second review, finding 4).
                "biennium": biennium,
                "biennium_reason": biennium_reason,
                # The recipient of THIS item's section, where exactly one is named; else null
                # with `appropriated_to_reason`. It used to be the bill's first recipient for
                # every item (oregon-budget#85 review, finding 5). The name is unchanged.
                "appropriated_to": recipient,
                "appropriated_to_reason": reason,
                "section_recipients": named,
                "section_kind": kind,
                "extraction_status": status,
                # #84: true / false / null(unknown). false = the mirror has no Enrolled
                # document on file for the bill (it keeps only Introduced and Enrolled), so
                # its rows are not shown to have passed. Filter on it before charting
                # anything as an appropriation.
                "bill_enrolled": fm.get("enrolled"),
                "human_reviewed": bool(fm.get("human_reviewed", False)),
                **r,
            })
    return {
        "note": (
            "GENERATED by src/build_story_exports.py — do not hand-edit. Every row of "
            "every bill's 'Line items' table, with its bill's extraction_status and "
            "bill_enrolled (false = no Enrolled document on file in the mirror, which "
            "keeps only Introduced and Enrolled documents: the rows are read from the "
            "mirrored text and are not shown to have passed). appropriated_to is the "
            "recipient of the item's OWN section where that section names exactly one body, "
            "and the biennium is the one the row's OWN section states (null, with "
            "biennium_reason, where it states none; an amending section states the earlier "
            "Act's); "
            "otherwise null, with appropriated_to_reason. section_kind says whether the "
            "section appropriates (\"appropriation\") or is an expenditure limitation, a "
            "restated earlier section or an adjustment -- those are not appropriations. NEVER "
            "SUM ACROSS STATUSES: line items and stated totals overlap differently per "
            "status, and a cross-status sum double-counts — segregate, or use one "
            "status class at a time. All parses are machine work with "
            "human_reviewed: false; the verbatim source line rides with every row so a "
            "reader can check the parse (MISMATCH rows exist because the check works)."),
        "n_items": len(items),
        "n_bills_with_items": bills_with,
        "by_extraction_status": dict(sorted(by_status.items())),
        "items": items,
    }


def build_vendor_concentration() -> dict:
    import duckdb
    con = duckdb.connect()
    rows = con.execute(f"""
        with sums as (
          select fiscal_year, agency, any_value(agency_1) as agency_name,
                 vendor, sum(expense) as v
          from read_parquet('{PARQUET_GLOB}')
          group by fiscal_year, agency, vendor
        ), ranked as (
          select *, row_number() over (partition by fiscal_year, agency
                                       order by v desc) as rk
          from sums
        )
        select fiscal_year, agency, any_value(agency_name),
               count(*) as n_payees, sum(v) as total,
               sum(case when rk <= 20 then v else 0 end) as top20
        from ranked group by fiscal_year, agency
        order by fiscal_year, agency
    """).fetchall()
    # agency code -> registry slug, from the crosswalk -- the source of record for an
    # agency's identity, and what the expenditure documents read too. Not from the join
    # documents: a join exists only for a bill with an Enrolled document on file (#84), so
    # an agency whose only joins sat on bills without one would have lost its slug.
    sys.path.insert(0, str(Path(__file__).parent))
    import link_agency_registry as registry_link
    cw = registry_link.load_crosswalk()
    index, _conflicts = registry_link.by_das_number(cw.get("mapping") or {})
    slug_by_code = {code: entry["slug"] for code, entry in index.items()
                    if entry.get("slug")}
    recs = []
    for fy, code, name, n_payees, total, top20 in rows:
        if not total:
            continue
        recs.append({
            "fiscal_year": int(fy), "agency_code": str(code), "agency_name": name,
            "agency_registry_slug": slug_by_code.get(str(code)),
            "n_payees": int(n_payees),
            "total_expense": round(float(total), 2),
            "top20_share": round(float(top20) / float(total), 4),
        })
    return {
        "note": (
            "GENERATED by src/build_story_exports.py — do not hand-edit. Per agency x "
            "fiscal year over the committed Parquet mirror (the same bytes the "
            "expenditure documents hash). VENDOR STRINGS ARE NOT DE-DUPLICATED "
            "upstream, so every top20_share here is a FLOOR — real concentration is "
            "higher, never lower. agency_registry_slug is null where the crosswalk "
            "(_meta/agency-crosswalk.yml) maps no slug to the agency code; null means "
            "unmapped, not unaffiliated."),
        "n_rows": len(recs),
        "rows": recs,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    outputs = {OUT_ITEMS: build_line_items(), OUT_VENDOR: build_vendor_concentration()}
    stale = []
    for path, data in outputs.items():
        text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
        if args.check:
            current = path.read_text(encoding="utf-8") if path.is_file() else ""
            if current != text:
                stale.append(path.name)
        else:
            path.write_text(text, encoding="utf-8")
            print(f"wrote {path.relative_to(REPO)}: "
                  f"{data.get('n_items', data.get('n_rows'))} row(s)")
    if args.check:
        if stale:
            print(f"STALE: {', '.join(stale)} — re-run src/build_story_exports.py",
                  file=sys.stderr)
            return 1
        print("story exports are current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
