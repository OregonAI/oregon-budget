"""The hybrid seam's disciplines, pinned.

These are OFFLINE tests. Every one that needs the API monkeypatches `soda.fetch`, because
a test suite that reaches data.oregon.gov fails when a third party has a bad afternoon and
teaches everyone to ignore it. Live reconciliation is a weekly job, not a per-PR gate.

Two rules are worth a test each, and both are about what must NOT happen:

  1. Live figures never merge into mirrored fields. This corpus has two provenance clocks,
     and the moment a live number lands in `total_expense` the document's own `retrieved`
     date starts vouching for a figure it never saw — a stale citation wearing a fresh
     timestamp, which still looks perfectly well-sourced.

  2. An unavailable API is never a zero. `unavailable`, `found: false`, and a result are
     three outcomes, and collapsing the first into the second turns an outage into the
     fiscal claim "no spending recorded".
"""
import asyncio
import inspect
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

pytest.importorskip("mcp", reason="needs corpus-toolkit[mcp]")

import soda                                                     # noqa: E402
from corpus_toolkit import config as config_mod                 # noqa: E402
from corpus_toolkit.mcp.framework import CorpusFramework        # noqa: E402
from corpus_toolkit.mcp.server import build_server              # noqa: E402

CONFIG = str(ROOT / "_meta" / "corpus.yml")
DOC = "expenditures-107-fy2024"


@pytest.fixture(scope="module")
def config():
    return config_mod.load(CONFIG)


@pytest.fixture
def offline(monkeypatch):
    """Every SODA call fails, as if the API were down."""
    def dead(dataset, params, timeout=90):
        return soda.SodaResult(rows=[], executed_query="offline", executed_at="now",
                               upstream_status="unavailable", detail="simulated outage")
    monkeypatch.setattr(soda, "fetch", dead)


@pytest.fixture
def canned(monkeypatch):
    """SODA returns a figure that DIFFERS from the mirror, simulating a restatement."""
    def fake(dataset, params, timeout=90):
        return soda.SodaResult(rows=[{"total": "999.99", "n": "7"}],
                               executed_query="canned", executed_at="2026-01-01T00:00:00Z")
    monkeypatch.setattr(soda, "fetch", fake)


def call(mcp, name, **kw):
    """Invoke a registered tool by name.

    `_tool_manager.call_tool` is a FastMCP internal and its signature changed in mcp 2.0:
    `context` became a REQUIRED positional. corpus-toolkit v1.8.0 supports both SDK majors
    (`mcp[cli]>=1.28,<3`) precisely so a corpus is not forced to move in lockstep, so a
    test that hardcodes one call shape breaks on whichever major CI happens to resolve.

    Bind by SIGNATURE, not by version number: the parameter list is the thing that varies,
    and reading it stays correct if a future major reorders or renames again. A version
    check would need editing every time the SDK moves.
    """
    mgr = mcp._tool_manager
    extra = {}
    if "context" in inspect.signature(mgr.call_tool).parameters:
        extra["context"] = None          # these tools take no Context; none is needed
    return asyncio.run(mgr.call_tool(name, kw, **extra))


# ---------------------------------------------------------------- registration

def test_corpus_tools_are_registered(config):
    names = {t.name for t in build_server(config)._tool_manager.list_tools()}
    assert {"list_datasets", "query_dataset"} <= names
    # The seam must ADD to the built-ins, never replace them.
    assert {"search_corpus", "get_document", "corpus_overview"} <= names


def test_backend_is_the_hybrid_one(config):
    assert CorpusFramework(config).backend.name == "hybrid"


# ------------------------------------------------- rule 1: never merge clocks

def test_live_figures_never_overwrite_mirrored_ones(config, canned):
    """The regression. Upstream says 999.99; the mirrored field must be untouched."""
    doc = CorpusFramework(config).get_document(DOC)
    assert doc["total_expense"] != "999.99", (
        "a live figure was written into a mirrored field — the document's `retrieved` "
        "date now vouches for a number it never saw")
    assert doc["live"]["total_expense"] == "999.99"
    assert doc["retrieved"] != doc["live"]["executed_at"], "the two clocks must differ"


def test_a_restatement_is_reported_not_hidden(config, canned):
    live = CorpusFramework(config).get_document(DOC)["live"]
    assert live["matches_mirror"] is False
    assert "delta_vs_mirror" in live
    assert "restated" in live["note"]


def test_matching_upstream_says_so(config, monkeypatch):
    fw = CorpusFramework(config)
    mirrored = fw.get_document(DOC)["total_expense"]
    monkeypatch.setattr(soda, "fetch", lambda d, p, timeout=90: soda.SodaResult(
        rows=[{"total": str(mirrored), "n": "1"}], executed_query="c", executed_at="t"))
    live = CorpusFramework(config).get_document(DOC)["live"]
    assert live["matches_mirror"] is True
    assert "delta_vs_mirror" not in live


# --------------------------------------------- rule 2: unavailable is not zero

def test_outage_is_not_a_zero_in_get_document(config, offline):
    doc = CorpusFramework(config).get_document(DOC)
    assert doc["live"]["upstream_status"] == "unavailable"
    assert "total_expense" not in doc["live"], "an outage was rendered as a figure"
    # The mirrored half must still be servable — that is the point of mirroring.
    assert doc["total_expense"]


def test_outage_is_not_a_zero_in_query_dataset(config, offline):
    r = call(build_server(config), "query_dataset", dataset="expenditures", agency="107")
    assert r["upstream_status"] == "unavailable"
    assert "total" not in r, "an outage was rendered as a total"
    assert "NOT a result of zero" in r["note"]


def test_health_reports_both_halves_separately(config, offline):
    h = CorpusFramework(config).backend.health()
    assert h["reachable"] is True, "documents stay servable when the API is down"
    assert h["live"]["reachable"] is False, "a half-broken corpus must say which half"


# ----------------------------------------------------- the totals-row trap

def test_budgeted_revenue_always_excludes_its_own_totals_row(config, monkeypatch):
    """Summing all 80 rows reports exactly double the biennial budget. Every query this
    tool issues must carry the exclusion, whatever else the caller asked for."""
    seen = {}

    def capture(dataset, params, timeout=90):
        seen.update(params)
        return soda.SodaResult(rows=[{"total": "1", "n": "1"}], executed_query="c",
                               executed_at="t")

    monkeypatch.setattr(soda, "fetch", capture)
    mcp = build_server(config)

    call(mcp, "query_dataset", dataset="budgeted_revenue")
    assert "dept_no != 'Totals'" in seen["$where"]

    seen.clear()
    call(mcp, "query_dataset", dataset="budgeted_revenue", dept_no="10700")
    assert "dept_no != 'Totals'" in seen["$where"], "exclusion dropped once a filter was added"


# ------------------------------------------------------------- input handling

def test_unknown_dataset_lists_the_real_ones(config):
    r = call(build_server(config), "query_dataset", dataset="nope")
    assert "error" in r and set(r["available"]) == {"expenditures", "budgeted_revenue",
                                                    "lottery"}


def test_unknown_column_is_refused_rather_than_passed_to_soql(config):
    r = call(build_server(config), "query_dataset", dataset="lottery", agency="107")
    assert "error" in r and "agency" in r["error"]
    assert "fiscal_year" in r["filterable_columns"]


def test_quotes_in_a_filter_cannot_break_out_of_the_literal(config):
    assert soda.build_where(vendor="O'BRIEN") == "vendor = 'O''BRIEN'"
    assert soda.build_where(vendor="x' OR '1'='1") == "vendor = 'x'' OR ''1''=''1'"


def test_truncated_groups_say_they_do_not_sum(config, monkeypatch):
    def fake(dataset, params, timeout=90):
        # build_server() calls health() first, which is an unlimited count(*) — assuming
        # every call carries $limit is what made the first version of this test fail.
        n = params.get("$limit")
        rows = ([{"agency": str(i), "total": "1", "n": "1"} for i in range(n)] if n
                else [{"n": "1"}])
        return soda.SodaResult(rows=rows, executed_query="c", executed_at="t")

    monkeypatch.setattr(soda, "fetch", fake)
    r = call(build_server(config), "query_dataset", dataset="expenditures",
             group_by="agency", limit=5)
    assert r["truncated"] is True and "do NOT sum" in r["note"]


def test_list_datasets_carries_the_warnings(config):
    by_key = {d["dataset"]: d for d in call(build_server(config), "list_datasets")["datasets"]}
    assert "Totals row" in by_key["budgeted_revenue"]["warning"]
    assert "NOT part of the statewide" in by_key["lottery"]["warning"]


# ------------------------------------------------ unreviewed extractions

def test_unreviewed_appropriations_are_flagged_not_served_as_fact(config):
    """Stage 3 figures are read out of bill prose by a regex. A misparse wearing a real
    bill citation is the most credible-looking wrong answer this corpus could produce, so
    every response must carry a block an agent cannot mistake for provenance."""
    doc = CorpusFramework(config).get_document("appropriations-2025r1-hb2408")
    r = doc["review_status"]
    assert r["human_reviewed"] is False
    assert r["servable_as_fact"] is False
    assert "UNREVIEWED" in r["warning"]
    # It must point at text a caller can actually trust instead.
    assert r["authoritative_text"] == "measure-2025r1-hb2408"


def test_get_document_returns_the_enrolled_field_and_a_no_enrolled_document_warning(config):
    """oregon-budget#84. The document body carries the banner, but a tool consumer reads the
    structured block, so the field and the plain statement ride in `review_status` too. The
    statement says what the mirror holds (it keeps only Introduced and Enrolled documents),
    not what became of the bill."""
    fw = CorpusFramework(config)
    r = fw.get_document("appropriations-2025r1-hb2408")["review_status"]
    assert r["enrolled"] is False
    assert r["bill_text_versions_available"] == ["Introduced"]
    w = r["warning"]
    assert "no Enrolled document on file" in w
    assert "keeps only Introduced and Enrolled documents" in w
    assert "never enrolled" not in w.lower() and "introduced version only" not in w.lower()
    for word in ("enacted", "signed", "vetoed", "became law", "died"):
        assert word not in w.lower(), word
    ok = fw.get_document("appropriations-2025r1-hb5002")["review_status"]
    assert ok["enrolled"] is True
    assert "no enrolled document" not in ok["warning"].lower()


def reviewed(fw, monkeypatch):
    """Pretend a person has reviewed the document: `human_reviewed: true` in its frontmatter,
    everything else as committed. Patched on the framework's own backend instance (the MCP
    loader imports budget_backend under its own module name, so a class patch would miss)."""
    real = fw.backend._mirrored_fields

    def fake(rel_path, keys=None):
        out = real(rel_path, keys)
        if "human_reviewed" in out:
            out["human_reviewed"] = True
        return out
    monkeypatch.setattr(fw.backend, "_mirrored_fields", fake)


def test_review_status_and_enrollment_are_independent_facts(config, monkeypatch):
    """Review A4: the enrolled field and its warning used to ride inside the
    `human_reviewed is False` branch, so the first human review of a bill with no Enrolled
    document on file silently dropped both. A person checking the figures against the quoted
    lines has not made the bill pass."""
    fw = CorpusFramework(config)
    reviewed(fw, monkeypatch)
    r = fw.get_document("appropriations-2025r1-hb2408")["review_status"]
    assert r["human_reviewed"] is True
    assert r["enrolled"] is False
    assert r["bill_text_versions_available"] == ["Introduced"]
    assert "no Enrolled document on file" in r["warning"]
    ok = fw.get_document("appropriations-2025r1-hb5002")["review_status"]
    assert ok["human_reviewed"] is True and ok["enrolled"] is True
    assert "warning" not in ok or "no Enrolled document" not in ok["warning"]


def test_mirrored_documents_carry_no_review_block(config):
    """The flag must mean something. Attaching it to everything would make it noise."""
    assert "review_status" not in CorpusFramework(config).get_document(DOC)


# ------------------------------------------------------------------ joins

def test_join_lookup_resolves_both_directions(config):
    """The contract's signature is join_lookup(document_id | dataset_key). Answering only
    the document side is what the pre-1.6.0 get_document workaround could already do; the
    dataset_key direction is the half that needed a real tool."""
    mcp = build_server(config)
    # Was hb4105 / agency 443; HB 4105 never got past Introduced, so #84 retired its join.
    # HB 5204 names several bodies and has a join for each (#85), so look for 525 among them.
    a = call(mcp, "join_lookup", document_id="appropriations-2024r1-hb5204")
    assert a["found"] and "525" in {j["agency_code"] for j in a["joins"]}
    b = call(mcp, "join_lookup", dataset_key="agency=525;fiscal_year=2024")
    assert b["found"] and b["join_documents"] >= 1


def test_no_join_is_not_no_relationship(config):
    """Some appropriations can never be joined (here a body the registry has no counterpart
    for). A bare empty result would read as 'these are unrelated'. Was
    appropriations-2025r1-hb2408 until FY2026 joined the 2025-27 biennium (#82), then
    2025r1-hb5006 (Emergency Board first) until #85 joined it to the other bodies it names;
    2023R1 HB 5048 names only the Elliott State Research Forest Authority."""
    r = call(build_server(config), "join_lookup",
             document_id="appropriations-2023r1-hb5048")
    assert r["found"] is False
    assert "not evidence no relationship exists" in r["note"]
    assert r["searched"] == "appropriations-2023r1-hb5048"


def test_a_bill_with_no_enrolled_document_has_no_join_and_the_tool_says_why(config):
    """oregon-budget#84. A bill whose mirrored text never got past Introduced gets no join,
    and `found: false` must not read as "nothing is known": the response names the reason
    and carries the field, whether asked by appropriation id or by the legislature's
    measure id."""
    for doc in ("appropriations-2025r1-hb2408", "measure-2025r1-hb2408"):
        r = call(build_server(config), "join_lookup", document_id=doc)
        assert r["found"] is False, doc
        assert r["enrolled"] is False
        assert r["bill_text_versions_available"] == ["Introduced"]
        n = r["note"]
        assert "no Enrolled document on file" in n
        assert "keeps only Introduced and Enrolled documents" in n
        assert "An Enrolled document means the bill passed both chambers" in n
        for word in ("never enrolled", "lists only these text versions", "enacted", "signed",
                     "vetoed", "became law", "died"):
            assert word not in n.lower(), word


def test_a_join_response_says_its_bill_is_enrolled(config):
    r = call(build_server(config), "join_lookup",
             document_id="appropriations-2025r1-hb5002")
    assert r["found"] is True
    assert r["joins"][0]["bill_enrolled"] is True


def test_a_partial_biennium_join_says_so_in_the_tool_response(config):
    """2025-27 has FY2026 actuals and no FY2027. The tool must hand a caller the field AND
    a warning, so a full-biennium appropriation is not read beside half a biennium."""
    # Was hb2408; that bill never got past Introduced, so #84 retired its join. hb5002 is
    # enrolled and also 2025-27.
    r = call(build_server(config), "join_lookup",
             document_id="appropriations-2025r1-hb5002")
    assert r["found"] is True
    j = r["joins"][0]
    assert j["biennium_coverage"] == "partial"
    assert j["biennium_fiscal_years"] == [2026, 2027]
    assert j["fiscal_years"] == [2026] and j["fiscal_years_not_mirrored"] == [2027]
    assert "PARTIAL BIENNIUM" in r["warning"]


def test_a_full_biennium_join_is_not_flagged_partial(config):
    r = call(build_server(config), "join_lookup",
             document_id="appropriations-2024r1-hb5204")
    assert r["joins"][0]["biennium_coverage"] == "full"
    assert "PARTIAL BIENNIUM" not in r["warning"]


def test_joins_never_claim_dollars_account_for_dollars(config):
    """The corpus's central fabrication risk. An agency's total spending does not account
    for any one appropriation, and the response must say so unprompted."""
    r = call(build_server(config), "join_lookup",
             document_id="appropriations-2024r1-hb5204")
    assert "never dollars with dollars" in r["warning"]
    assert all(j["human_reviewed"] is False for j in r["joins"])


def test_every_join_records_the_biennium_assumption(config):
    """Mapping a biennium onto fiscal years is the single most likely source of a
    plausible wrong number, so it travels with the join rather than living in a script."""
    r = call(build_server(config), "join_lookup",
             document_id="appropriations-2024r1-hb5204")
    assert "fiscal year runs 1 July" in r["joins"][0]["biennium_to_fiscal_year_assumption"]


def test_join_lookup_returns_one_join_per_recipient_with_the_bills_own_wording(config):
    """HB 3992 (2025 special session) appropriates to two bodies in separate sections; both
    are joined (oregon-budget#85), and each response says what the BILL calls its recipient
    apart from the registry's name for the body (#86)."""
    r = call(build_server(config), "join_lookup", document_id="appropriations-2025s1-hb3992")
    assert r["found"] is True
    by_code = {j["agency_code"]: j for j in r["joins"]}
    assert sorted(by_code) == ["107", "143"]
    das = by_code["107"]
    assert das["bill_recipients"][0]["name"] == "Oregon Department of Administrative Services"
    assert das["bill_recipients"][0]["stated_amounts"] == [500000]
    assert das["bill_recipient_count"] == 2
    assert das["agency_registry_name"]


def test_an_enrolled_appropriation_outside_the_mirror_is_not_called_unrelated(config):
    """2017R1 SB 5508 has an Enrolled document, but its biennium (FY2016-17) is before the
    mirror. Its text does name bodies, but only inside adjustment sections ("the appropriation
    made to X ... is increased by": 40 sections, 19 of them of an "appropriation made to" a
    body), which the extractor does not read as recipients, so no join can ever be built for
    it. The tool must say 'no join recorded', never 'no relationship'. (oregon-budget#87: no tool test covered
    an appropriation that can never be joined.)"""
    r = call(build_server(config), "join_lookup", document_id="appropriations-2017r1-sb5508")
    assert r["found"] is False and r["join_documents"] == 0
    assert "not evidence no relationship exists" in r["note"]
