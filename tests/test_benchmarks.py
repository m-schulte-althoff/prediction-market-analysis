"""Regression checks for the exact crosswalk and the two newly reviewed Fed pairs."""

from pathlib import Path

import pandas as pd
import pytest

from src.benchmarks import BUNDLE, benchmark_tables, verified_records


def test_two_fed_thresholds_and_steyer_are_distinct() -> None:
    """Concordance and the earlier eleven-row inventory do not imply equal targets."""

    records = verified_records()
    matches = pd.read_csv(BUNDLE / "matching-high-confidence.csv", dtype=str)
    crosswalk, ranks, timeline = benchmark_tables(matches, records)
    assert len(crosswalk) == crosswalk.pair_id.nunique() == 11
    assert crosswalk.earlier_inventory.sum() == 9
    assert crosswalk.kalshi_recorded.eq(crosswalk.gamma_implied).all()
    assert set(crosswalk.loc[~crosswalk.earlier_inventory, "gamma_id"]) == {"254579", "254580"}
    assert "at least" in str(crosswalk.set_index("gamma_id").at["254580", "rule_comparison"])
    observed = ranks.loc[ranks["rank"].eq(3), ["first_recorded", "advance_implied"]]
    assert observed.values.tolist() == [[0, 0]]
    assert len(timeline) == 7
    changed = matches.copy()
    changed.loc[0, "polymarket_rule"] = "Different predicate"
    with pytest.raises(ValueError, match="inventory"):
        benchmark_tables(changed, records)


def test_another_evidence_manifest_cannot_inherit_the_dated_interpretation(tmp_path: Path) -> None:
    """A changed document with new checksums still requires a substantive review."""

    (tmp_path / "SHA256SUMS").write_text("different manifest\n")
    with pytest.raises(ValueError, match="manifest changed"):
        verified_records(tmp_path)
