"""The registry `name` is a join key of last resort (oregon-budget#86), so a pin bump must not
let it collide (oregon-budget#85 review, finding 8).

`build_joins.erf_agencies` keys a coded registry row on `oar_name`, every alias, and -- last,
never displacing a key already held -- `name`. That is only safe while no string is held by
two rows, directly or through the "Oregon"/"State" variants `resolve_agency` also tries, and
while no `name` is so short or generic that a bill's wording of some other body would equal it.
`link_agency_registry.registry_key_problems` is the gate; it runs in `--verify-registry`, and
in CI on the pinned registry. Synthetic registries: the check is about the shape of the data.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import link_agency_registry as lar                              # noqa: E402


def row(slug, name, code="100", oar=None, aliases=()):
    return {"slug": slug, "name": name, "oar_name": oar or name, "das_agency_number": code,
            "aliases": list(aliases) or None}


CLEAN = [row("a", "Department of Revenue", "150"),
         row("b", "Department of Transportation", "730"),
         row("c", "State Forestry Department", "629", oar="Department of Forestry"),
         row("d", "Employment Department", "471"),
         row("u", "Oregon Board of Psychology", None)]


def test_a_registry_whose_keys_are_each_held_by_one_row_passes():
    assert lar.registry_key_problems(CLEAN) == []


def test_a_name_equal_to_another_rows_alias_is_a_collision():
    reg = CLEAN + [row("x", "Forestry Department of Oregon", "630",
                       aliases=["State Forestry Department"])]
    (p,) = lar.registry_key_problems(reg)
    assert "state forestry department" in p and "c, x" in p


def test_a_name_that_differs_only_by_oregon_or_state_from_another_rows_key_is_a_collision():
    """resolve_agency tries "oregon X", X without "oregon " and X without "state ", so a bill
    saying "Employment Department" would reach whichever row holds either spelling."""
    reg = CLEAN + [row("y", "Oregon Employment Department", "472")]
    assert any("Employment Department" in p for p in lar.registry_key_problems(reg))
    reg = CLEAN + [row("z", "State Department of Revenue", "151")]
    assert any("Department of Revenue" in p for p in lar.registry_key_problems(reg))


def test_two_rows_with_the_same_name_collide():
    reg = CLEAN + [row("dup", "department of revenue", "999")]
    assert lar.registry_key_problems(reg)


def test_a_row_without_a_das_number_is_not_a_join_key_so_cannot_collide():
    reg = CLEAN + [row("n", "Department of Revenue", None)]
    assert lar.registry_key_problems(reg) == []


def test_a_one_word_or_all_generic_name_is_refused():
    for name in ("Board", "Department of State Board", "Commission"):
        reg = CLEAN + [row("g", name, "321")]
        assert any(repr(name) in p or name in p for p in lar.registry_key_problems(reg)), name


def test_the_shortest_real_names_pass():
    """The threshold comes from the pinned registry: its 80 coded names run from two words
    ("Judicial Department", "Employment Department", "Legislative Assembly") up, each with a
    word that names something. Three words would have refused three real bodies."""
    reg = [row("j", "Judicial Department", "198"), row("l", "Legislative Assembly", "155")]
    assert lar.registry_key_problems(reg) == []


def test_a_one_word_name_that_is_not_generic_is_still_too_short():
    """MIN_NAME_WORDS is 2 on its own, not only through the generic-word list: "Treasury" has
    no generic word and would equal a bill's wording of any body that calls itself that."""
    reg = CLEAN + [row("t", "Treasury", "170")]
    (p,) = lar.registry_key_problems(reg)
    assert "'Treasury'" in p and "too short" in p


# ---- second review, finding 9: aliases, and rows that are not join keys themselves ---------

def test_a_coded_alias_equal_to_an_uncoded_rows_name_is_a_collision():
    """A bill naming the uncoded board would resolve, silently, to the coded body whose alias
    it is. CLEAN already holds the uncoded row "Oregon Board of Psychology"."""
    reg = CLEAN + [row("m", "Mental Health Regulatory Agency", "836",
                       aliases=["Oregon Board of Psychology"])]
    (p,) = lar.registry_key_problems(reg)
    assert "oregon board of psychology" in p.lower() and "m" in p and "u" in p


def test_a_coded_alias_that_differs_from_an_uncoded_name_only_by_oregon_or_state_collides():
    reg = CLEAN + [row("m", "Mental Health Regulatory Agency", "836",
                       aliases=["Board of Psychology"])]
    assert any("Board of Psychology" in p for p in lar.registry_key_problems(reg))
    reg = [r for r in CLEAN if r["slug"] != "u"] + [
        row("u", "Board of Psychology", None),
        row("m", "Mental Health Regulatory Agency", "836",
            aliases=["Oregon Board of Psychology"])]
    assert any("Board of Psychology" in p for p in lar.registry_key_problems(reg))


def test_an_uncoded_alias_equal_to_a_coded_name_is_a_collision():
    reg = CLEAN + [row("v", "Some Uncoded Body", None, aliases=["Department of Revenue"])]
    assert any("department of revenue" in p.lower() for p in lar.registry_key_problems(reg))


def test_an_uncoded_row_that_shares_nothing_with_a_coded_one_still_passes():
    reg = CLEAN + [row("v", "Some Uncoded Body", None, aliases=["Uncoded Body Alias"])]
    assert lar.registry_key_problems(reg) == []


def test_a_generic_alias_or_oar_name_is_refused_like_a_generic_name():
    for alias in ("Board", "State Department", "The Commission", "Oregon"):
        reg = CLEAN + [row("g", "Mental Health Regulatory Agency", "836", aliases=[alias])]
        assert any(repr(alias.lower()) in p or "generic" in p for p in
                   lar.registry_key_problems(reg)), alias
    reg = CLEAN + [row("g", "Mental Health Regulatory Agency", "836", oar="Board")]
    assert any("too generic" in p for p in lar.registry_key_problems(reg))


def test_an_acronym_alias_is_a_legitimate_one_word_key():
    """The pinned registry's acronym aliases ("OHA", "DAS", "PERS") are single words; the
    generic-word rule refuses an alias of kind-of-body words only, never a short one."""
    reg = CLEAN + [row("g", "Mental Health Regulatory Agency", "836", aliases=["MHRA"])]
    assert lar.registry_key_problems(reg) == []


def test_a_real_looking_multi_word_alias_passes():
    reg = CLEAN + [row("g", "Mental Health Regulatory Agency", "836",
                       aliases=["Mental Health Regulatory Board"])]
    assert lar.registry_key_problems(reg) == []
