"""Reconstruct the dated benchmark exhibits from the checked documentary archive."""

import hashlib
import json
from pathlib import Path
from typing import Any

import pandas as pd

from src.anecdotes import _settlement_evidence

BUNDLE = Path(__file__).resolve().parents[1] / "_bundle" / "research-note"


def verified_records(directory: Path = BUNDLE) -> dict[str, Any]:
    """Check all archived research inputs before using the attributed historical decisions."""

    manifest = directory / "SHA256SUMS"
    if hashlib.sha256(manifest.read_bytes()).hexdigest() != MANIFEST_SHA256:
        raise ValueError("Documentary evidence manifest changed")
    for line in manifest.read_text().splitlines():
        digest, name = line.split("  ", 1)
        if hashlib.sha256((directory / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Documentary evidence changed: {name}")
    records: dict[str, Any] = json.loads((directory / "comparison-records.json").read_bytes())
    return records


def benchmark_tables(
    matches: pd.DataFrame, records: dict[str, Any], directory: Path = BUNDLE
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Reconcile the exact two inventories and reconstruct observed amounts and dates."""

    current = pd.read_csv(directory / "matching-high-confidence.csv", dtype=str)
    earlier = pd.read_csv(directory / "matching-candidate-audit.csv", dtype=str)
    active = matches.loc[matches.match_label.eq("high_confidence")]
    keys = [
        "underlying_event_id",
        "kalshi_ticker",
        "polymarket_id",
        "kalshi_rule",
        "polymarket_rule",
    ]
    for frame in (active, current):
        if frame.underlying_event_id.duplicated().any():
            raise ValueError("Duplicate candidate pair")

    def inventory(frame: pd.DataFrame) -> set[tuple[str, ...]]:
        return set(frame[keys].astype(str).itertuples(index=False, name=None))

    if inventory(active) != inventory(current):
        raise ValueError("The live candidate inventory differs from the dated research note")

    kalshi = {r["ticker"]: r for r in records["kalshi"]}
    gamma = {r["id"]: r for r in records["polymarket"]}
    previous = set(earlier.underlying_event_id)
    rows = []
    interpretations = {
        "GOVPARTYNJ-25": "Party and inauguration with acceleration option / named election winner",
        "KXATTENDSOTU": "Attendance with different evidentiary sources and cancellation fallback",
        "KXGOVFLNOMR-26": "Republican nomination / primary winner with no-primary fallback",
        "KXSENATETXD-26": "Democratic nomination / primary winner with no-primary fallback",
        "RATECUTCOUNT-24DEC31": "Exact units in calendar year / exact units by December meeting",
    }
    for pair in current.sort_values("underlying_event_id").to_dict("records"):
        k, p = kalshi[str(pair["kalshi_ticker"])], gamma[str(pair["polymarket_id"])]
        decision = interpretations[k["event_ticker"]]
        if p["id"] == "254580":
            decision = "Exactly six calendar-year units / at least six by December meeting"
        rows.append(
            {
                "pair_id": pair["underlying_event_id"],
                "kalshi_id": k["ticker"],
                "gamma_id": p["id"],
                "kalshi_event": k["event_ticker"],
                "gamma_event": p["events"][0]["id"],
                "earlier_inventory": pair["underlying_event_id"] in previous,
                "rule_comparison": decision,
                "kalshi_recorded": float(_settlement_evidence("Kalshi", k)[0]),
                "gamma_implied": float(_settlement_evidence("Polymarket", p)[0]),
                "kalshi_settled_utc": k["settlement_ts"],
                "gamma_closed_utc": p["closedTime"],
                "unrestricted_equivalence": "unestablished",
            }
        )
    crosswalk = pd.DataFrame(rows)
    california_k = {
        r["yes_sub_title"]: r
        for r in kalshi.values()
        if r["event_ticker"] == "KXCAGOVPRIMARY1ST-26JUN02-1ST"
    }
    california_p = {
        r["groupItemTitle"]: r for r in gamma.values() if r["events"][0]["id"] == "97502"
    }
    ranks = []
    for name, rank, share in records["certified_top_three"]:
        if name in california_p and name in california_k:
            k, p = california_k[name], california_p[name]
            ranks.append(
                {
                    "candidate": name,
                    "rank": rank,
                    "vote_percent": float(share),
                    "kalshi_id": k["ticker"],
                    "gamma_id": p["id"],
                    "first_recorded": float(_settlement_evidence("Kalshi", k)[0]),
                    "advance_implied": float(_settlement_evidence("Polymarket", p)[0]),
                }
            )
    nj = crosswalk.loc[crosswalk.kalshi_id.eq("GOVPARTYNJ-25-D")].iloc[0]
    timeline = pd.DataFrame(
        [
            *records["nj_timeline"],
            [nj.gamma_closed_utc, "Gamma closure", "venue"],
            [nj.kalshi_settled_utc, "Kalshi settlement", "venue"],
        ],
        columns=["date", "milestone", "source"],
    )
    return crosswalk, pd.DataFrame(ranks), timeline


MANIFEST_SHA256 = "f2f24dedaf59f28541ea75d407e4699a371b688e912c562ca08c2576836abb5a"
