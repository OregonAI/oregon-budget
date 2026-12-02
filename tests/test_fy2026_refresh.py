"""The two things the FY2026 refresh (2026-12-02) found the generators could not do.

Offline: reads only the committed Parquet, manifest and documents. The CI test job installs
duckdb but not pyarrow, so the Parquet is read with duckdb and the one test of the ingester
(which imports pyarrow) is skipped where pyarrow is absent.
"""
import json
import sys
from pathlib import Path

import duckdb
import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build_documents  # noqa: E402


def test_a_missing_class_label_is_printed_as_missing_not_borrowed():
    assert build_documents.label_of("DEBT SERVICE") == "Debt Service"
    assert build_documents.label_of(None) == build_documents.NO_LABEL


def test_fy2026_documents_say_the_label_was_not_published_where_the_source_omits_it():
    """Agency 107's FY2026 rows carry no `budget_class_1` at all (measured in the committed
    Parquet below, not assumed), so its document must print the code with NO_LABEL and say
    why; agency 107's FY2025 rows all carry one, so that document must not."""
    parquet = ROOT / "data/expenditures/expenditures-2026.parquet"
    [(rows, labelled)] = duckdb.sql(
        f"select count(*), count(budget_class_1) from '{parquet}' where agency = '107'").fetchall()
    assert rows > 0 and labelled == 0
    new = (ROOT / "expenditures/expenditures-107-fy2026.md").read_text()
    old = (ROOT / "expenditures/expenditures-107-fy2025.md").read_text()
    assert build_documents.NO_LABEL in new
    assert "No label has been filled in from another year." in new
    assert build_documents.NO_LABEL not in old


def test_a_year_that_was_not_refetched_keeps_the_date_it_was_fetched_on():
    """FY2019-FY2025 were fetched 2026-07-28 and still reconcile; only FY2026 was fetched
    2026-12-02. Each document's `retrieved` is its own file's date, not the last run's."""
    man = json.loads((ROOT / "data/expenditures/manifest.json").read_text())
    dates = {e["fiscal_year"]: e["mirrored_at"][:10] for e in man["files"]}
    assert dates["2019"] == dates["2025"] == "2026-07-28"
    assert dates["2026"] >= "2026-12-02"
    for year in ("2019", "2026"):
        fm = yaml.safe_load((ROOT / f"expenditures/expenditures-107-fy{year}.md")
                            .read_text().split("---\n", 2)[1])
        assert str(fm["retrieved"]) == dates[year]


def test_previous_dates_fall_back_to_the_manifest_date_for_entries_written_before_per_file_dates(
        tmp_path, monkeypatch):
    pytest.importorskip("pyarrow")
    import ingest_expenditures
    m = tmp_path / "manifest.json"
    m.write_text(json.dumps({"mirrored_at": "2026-07-28T02:07:14Z", "files": [
        {"fiscal_year": "2019"}, {"fiscal_year": "2026", "mirrored_at": "2026-12-02T15:51:55Z"}]}))
    monkeypatch.setattr(ingest_expenditures, "MANIFEST", m)
    assert ingest_expenditures._previous_dates() == {
        "2019": "2026-07-28T02:07:14Z", "2026": "2026-12-02T15:51:55Z"}
