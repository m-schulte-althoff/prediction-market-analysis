"""Generate the approved case-led manuscript and bounded supplementary evidence."""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

import pandas as pd

from src.anecdotes import add_claim_relations
from src.benchmarks import BUNDLE, benchmark_tables, verified_records
from views import (
    benchmark_mechanism,
    case_amounts,
    conceptual_schematic,
    nj_timeline,
    rank_schedule,
    withheld_figure,
)


def _records(frame: pd.DataFrame) -> list[dict[str, object]]:
    """Convert pandas records to mappings with explicit string keys."""

    return [
        {str(key): value for key, value in record.items()}
        for record in frame.to_dict(orient="records")
    ]


def _value(record: dict[str, object], key: str) -> float:
    """Convert one model-table cell to a float."""

    return float(str(record[key]))


def coverage_table(contracts: pd.DataFrame) -> pd.DataFrame:
    """Summarize market counts, dates, and volume by platform."""

    return (
        contracts.groupby("platform", sort=True)
        .agg(
            contracts=("contract_id", "nunique"),
            first_open=("open_timestamp", "min"),
            last_resolution=("resolution_timestamp", "max"),
            resolved_outcome=("outcome", lambda values: int(values.isin(["yes", "no"]).sum())),
            median_volume=("volume", "median"),
            total_volume=("volume", "sum"),
            categories=("category", "nunique"),
        )
        .reset_index()
    )


def semantic_examples(contracts: pd.DataFrame) -> pd.DataFrame:
    """Return representative low/high-score contracts from both platforms."""

    examples: list[pd.DataFrame] = []
    for _, group in contracts.groupby("platform", sort=True):
        ordered = group.sort_values(["determinacy_score", "volume"], ascending=[True, False])
        examples.extend([ordered.head(2), ordered.tail(2)])
    columns = [
        "platform",
        "platform_contract_id",
        "question",
        "source_specificity",
        "temporal_specificity",
        "outcome_definition",
        "edge_completeness",
        "discretion_clarity",
        "determinacy_score",
        "rule_word_count",
    ]
    return pd.concat(examples, ignore_index=True)[columns]


def _model_record(models: pd.DataFrame, name: str) -> dict[str, object] | None:
    """Return one named model record when it was estimable."""

    if models.empty:
        return None
    rows = models.loc[models["model"] == name]
    return None if rows.empty else _records(rows)[0]


def _estimate(record: dict[str, object], uncertainty: str = "SE") -> str:
    """Format a coefficient with uncertainty and sample size."""

    return (
        f"{_value(record, 'coefficient'):.3f} ({uncertainty} "
        f"{_value(record, 'std_error'):.3f}, p={_value(record, 'p_value'):.3g}, "
        f"n={int(_value(record, 'n')):,})"
    )


def _write_lines(path: Path, lines: list[str]) -> None:
    """Write a deterministic UTF-8 research document."""

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def representation_bridge_lines() -> list[str]:
    """Explain the forecast target and fractional payout with ordinary expected-value reasoning."""

    return [
        'Write r_c(ω) for the amount paid by contract c in a fully specified relevant history ω, normalized so that a full payout is one. A history includes the event facts and any required reference prices or authority decisions. Under a common probability distribution μ, the expected payout is:',
        '',
        '```text\nq_c = E_μ[r_c]\nq_A − q_B = E_μ[r_A − r_B]\n```',
        '',
        'If r_c can take only zero and one, q_c is the probability of the condition that pays one. With fractional amounts, q_c is an expected amount. For example, a 20% chance of receiving one dollar and a 30% chance of receiving 50 cents contribute 35 cents to expected payout. These probabilities are a synthetic illustration. A binary occurrence, such as departure from office, need not imply a binary settlement when the contract contains a fractional exception.',
        '',
        'This distinction concerns what is valued. Observed price p_c also reflects trading conditions, including liquidity, spreads, fees and risk preferences. Different payout mappings can have different expected values under common beliefs; a separating scenario alone does not establish that their expected values differ. The scenario may have zero probability, or differences elsewhere may offset it. The expected-value identity clarifies the comparison without identifying an empirical price effect.',
    ]


def coherence_status_lines(cases: pd.DataFrame, diagnostics: pd.DataFrame) -> list[str]:
    """Report semantic and observation eligibility separately from realized cases."""

    applicable = int(cases.coherence_test_applicable.sum()) if not cases.empty else 0
    estimated = int(diagnostics.status.eq("estimated").sum()) if not diagnostics.empty else 0
    return [
        f"The case inventory contains {len(cases)} exhibits; {applicable} supply a validated binary marginal restriction. {estimated} observation-level price diagnostics are estimable.",
        "",
        "The saved price histories are a dormant diagnostic panel. Original observations are clipped to the supported window before aggregation, and source timestamps and fill ages are retained. Daily labels and forward fills do not certify fresh synchronized quotes. No general divergence–price effect, trader misunderstanding, or forecast-accuracy advantage is established. Missing excess values mean insufficient evidence.",
    ]


def platform_profile_lines(profiles: pd.DataFrame) -> list[str]:
    """Render literal text components as descriptions of selected portfolios."""

    if profiles.empty:
        return ["Platform text profiles unavailable."]
    overall = profiles.loc[profiles.stratum.eq("all")].set_index("platform")
    platforms = sorted(overall.index.astype(str))
    lines = [
        "| Sampled text feature | " + " | ".join(platforms) + " |",
        "|---|" + "---:|" * len(platforms),
    ]
    for label, column, fmt in (
        ("Contracts", "contracts", ",.0f"),
        ("Exploratory rule-text specificity index", "mean_determinacy", ".3f"),
        ("Authority/source cue score", "source_specificity", ".3f"),
        ("Date/time cue score", "temporal_specificity", ".3f"),
        ("Definition/threshold cue score", "outcome_definition", ".3f"),
        ("Edge-clause cue score", "edge_completeness", ".3f"),
        ("Discretion-term score (1 − penalty)", "discretion_clarity", ".3f"),
        ("Threshold-flag share", "threshold_flag_share", ".1%"),
        ("Mean analyzed text length (words)", "mean_text_words", ".1f"),
    ):
        cells = [format(float(overall.loc[platform, column]), fmt) for platform in platforms]
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    lines.extend([
        "",
        "The five components are mean weighted cue scores, not frequencies of institutionally determinate rules. The discretion-term score is max(0, 1 − 0.25 × the number of distinct configured phrases); 0.811 does not mean 81.1% of rules lack a flag. The legacy column `determinacy_score` stores their exploratory mean, without independent human construct validation. The threshold flag contributes to that index, so stratification is descriptive. Measurement repairs and field-placement invariance are documented in the measurement note.",
        "",
    ])
    for platform in platforms:
        row = overall.loc[platform]
        lines.append(f"- {platform}: {row['families']:,.0f} API families; top five contain {row['top_five_family_share']:.1%} of rows; {row['varying_families']:,.0f} families ({row['contracts_in_varying_families']:,.0f} rows) vary internally in the index.")
    lines.append("Kalshi series and Polymarket events have different granularity. Their family counts and concentration do not rank platform diversity.")
    return lines


def sample_limit_lines(contracts: pd.DataFrame) -> list[str]:
    """State the fixed sample's provenance and unrecoverable selection boundaries."""

    counts = contracts.groupby("platform").size()
    description = "; ".join(f"{platform}: {count:,}" for platform, count in counts.items())
    return [
        f"The fixed historical sample contains {len(contracts):,} contracts ({description}). Raw normalization reconciles 12,253 Kalshi rows minus two missing titles and 8,000 retained Polymarket rows minus 751 unsupported outcome-label rows. Raw snapshots remain unchanged.",
        "",
        "Kalshi coverage selects 120 high-volume series and caps each acquisition tier. Polymarket coverage selects high-volume closed markets using a flawed historical sports filter. `gameStartTime` wrongly flagged named minerals and suit markets as sports. The classifier is repaired for future acquisition; omitted historical records are not restored by that repair. The 23,700 scanned minus 8,000 retained difference is 15,700, with no established sports/overflow split. These portfolios are purposive, use different category/family schemes, and support no population ranking.",
        "",
        "September 10 is the legacy snapshot label, not a verified HTTP acquisition timestamp. Three Gamma market records and parent events attached to 287 contracts carry September 11 updates (98 distinct parent events). These fields do not timestamp a specific rule edit. Missing historical caches now fail before network access. Date-only retrieval boundaries and metadata elapsed time are exposure proxies. The audit separates scheduled future openings, positive-volume same-day openings and close-before-open records; neither clipping nor alternate date conventions establishes that rules preceded trading.",
        "",
        "Outcome provenance separates Kalshi recorded binary results and scalar settlements from Polymarket final-status endpoint prices and unresolved price inference. Fifteen proposed-status and 38 missing-status endpoint records are qualified separately; two `settled` statuses count as recorded final status. Six Kalshi scalar settlements and ten Polymarket intermediate-price cases remain separate categories. See [data sources](../DATA_SOURCES.md) and the sample audit tables for the exact ledger.",
    ]


def case_exhibit_lines(cases: pd.DataFrame, *, observed_only: bool = False) -> list[str]:
    """Introduce each event before interpreting its audited conditions and evidence."""

    if cases.empty:
        return ["Case evidence unavailable."]
    audited = add_claim_relations(cases)
    priority = {"hilton-first-vs-advance": 0, "minerals-observed-chronology": 1, "khamenei-death-allocation": 2, "suit-adjudication-episode": 3}
    rows = sorted(_records(audited), key=lambda row: (priority.get(str(row["case_id"]), 9), str(row["case_id"])))
    narratives = {
        "hilton-first-vs-advance": "The Kalshi claim rewarded first place and allowed a proportional payout for exact ties. The Polymarket claim rewarded advancement, for which either of the top two positions qualified. Hilton's untied second place therefore produced NO and a recorded zero settlement on Kalshi, alongside a resolved Polymarket endpoint implying a full unit. The common election result supports both outcomes because the contracts select different achievements.",
        "minerals-observed-chronology": "The earlier contract accepted a public announcement of an agreement by March 31. The later contract required signing or formal adoption by April 30 and excluded an announcement alone. These are successive milestones with different windows. The recorded YES outcomes show that such differences need not produce a realized split: an announcement can satisfy the earlier condition, and a subsequent signature can satisfy the later one.",
        "khamenei-death-allocation": "The Kalshi description covered departure before July 1, 2026 and qualifying announcements, but treated a death-only departure through a pre-death price or a committee's fair allocation. Its record reports a scalar settlement of $0.45. The Polymarket rule covered loss of the position or ability to perform its duties by June 30, 11:59 PM ET; its record shows resolved YES, corresponding to $1. Identifying the departure answers the event question, while valuing the Kalshi claim also requires the allocation rule and its reference inputs.",
        "suit-adjudication-episode": "The contract required authentic images or video taken and released within the stated window and named a consensus of credible reporting as its resolution source. The creator's July 1 update addressed whether that reporting criterion had been met. The recorded outcome is NO, corresponding to a zero payout, and the pinned protocol state corroborates it. The dated updates make the institutional application observable: the May 29 dispute acknowledgment preceded the June 24 appearance, while the July 1 clarification followed the window's close. The photograph alone cannot explain the whole dispute history.",
    }
    lines: list[str] = []
    for row in rows:
        observed = str(row.get("evidence_kind", "")).startswith("observed_") or str(row.get("scenario_status", "")).lower().startswith(("observed", "realized"))
        if observed_only and not observed:
            continue
        lines.extend([f"**{row['phenomenon']}.**", ""])
        if not bool(row.get("claim_relation_validated", False)):
            lines.extend(["Case-specific assertions are withheld pending source-version or changed-input review.", ""])
            continue
        lines.extend([str(row["witness_state"]), ""])
        narrative = narratives.get(str(row["case_id"]))
        if narrative and row.get("evidence_kind") in {"observed_settlement_divergence", "observed_chronology", "observed_adjudication"}:
            lines.extend([narrative, ""])
        elif row.get("b_contract_id") == "not-a-second-contract":
            lines.extend([f"The written condition is {row['signature_a']}. The recorded outcome is {row['payout_a']}. This is one contract with a named resolution procedure. {row.get('explanation', '')}", ""])
        else:
            basis = "The records show" if observed else "The hypothetical scenario implies"
            lines.extend([f"The {row['a_platform']} condition is {row['signature_a']}; the {row['b_platform']} condition is {row['signature_b']}. {basis} {row['a_platform']}: {row['payout_a']}; {row['b_platform']}: {row['payout_b']}. {row.get('explanation', '')}", ""])
        lines.extend([str(row.get("audit_note", "")), ""])
        links = "; ".join(f"[{row[f'{side}_platform']} {row[f'{side}_contract_id']}]({row[f'{side}_url']})" for side in ("a", "b") if str(row.get(f"{side}_url", "")).startswith("https://"))
        raw_sources = row.get("event_sources")
        sources = json.loads(raw_sources) if isinstance(raw_sources, str) and raw_sources else []
        links += "; " + "; ".join(f"[event source]({item['url']})" for item in sources) if sources else ""
        lines.extend([f"Source records: {links}.", ""])
    return lines or ["Observed cases require the explicitly versioned source bundle."]


def _opening_lines(cases: pd.DataFrame) -> list[str]:
    """Explain the primary system, claims and use consequence only after re-audit."""

    audited = add_claim_relations(cases) if not cases.empty else cases
    realized = audited.loc[audited.case_id.eq("hilton-first-vs-advance")] if not audited.empty else audited
    if not realized.empty and bool(realized.claim_relation_validated.all()):
        return [
            "Hilton finished second in California’s top-two primary. Kalshi recorded a zero first-place settlement and Polymarket’s resolved advancement endpoint implied one. A published cross-venue election evaluation explicitly selected advancement and excluded finishing order.",
            "",
        ]
    return ["A forecast comparison requires a specified contractual target and source-supported payout evidence. Case-specific opening assertions are withheld until the required input audit is valid.", ""]


def supplementary_model_lines(models: pd.DataFrame) -> list[str]:
    """Present final estimates with their actual covariance and confidence intervals."""

    lines = ["| Specification | Coefficient | 95% interval | Uncertainty | n |", "|---|---:|---:|---|---:|"]
    for name in ("cohort_exposure_adjusted", "cohort_exposure_adjusted_hc3", "within_family_kalshi", "within_family_polymarket"):
        row = _model_record(models, name)
        if row is not None:
            covariance = str(row.get("covariance", "family-clustered" if name != "cohort_exposure_adjusted_hc3" else "HC3"))
            lines.append(f"| {name} | {_value(row, 'coefficient'):.4f} | [{_value(row, 'ci_lower'):.4f}, {_value(row, 'ci_upper'):.4f}] | {covariance}; SE {_value(row, 'std_error'):.4f} | {int(_value(row, 'n')):,} |")
    lines.extend([
        "", "The preferred pooled coefficient uses one within-platform SD of the text index and standardized log cumulative volume. Its family clusters are qualified by platform. HC3 uses the same formula and rows as a covariance comparison. Within-family models use internally varying families and a different residual-score SD; their magnitudes are not directly comparable to the pooled coefficient.",
        "", "Volume selection, retrospective rules, family concentration and incomplete exposure metadata limit interpretation to these selected portfolios. Subgroup significance differences do not test heterogeneity.",
        "", "The October cycle's [independent reproduction](paper-revision/2026-10-15-01/scratch-empirics/reproduction-results.json) uses the final field-invariant features. Its top five families contribute 66.86% of focal sandwich variance. Omitting the largest family by row count (2,000 rows) gives β=−0.1199, family-clustered SE 0.0402 and 95% interval [−0.1986, −0.0411], n=17,500. This bounded diagnostic does not establish broad robustness or causality. The older 69.48% concentration belongs to the earlier frozen specification and is retained only as historical evidence. No further deletion grid was run.",
    ])
    return lines


def write_supplementary_results(path: Path, models: pd.DataFrame, error_models: pd.DataFrame, panel_summary: pd.DataFrame, matched_models: pd.DataFrame) -> None:
    """Keep activity, terminal-error and dormant panel evidence outside the main argument."""

    lines = [
        "# Supplementary analysis", "", "The [documentary supplement](BENCHMARK_SUPPLEMENT.md) gives the complete pair-ID comparison, historical instruments and specification comparisons.", "", "## Text measurement and portfolio context", "",
        "The [measurement note](MEASUREMENT_NOTE.md) retains the composite definition and repair history. [Component profiles](tables/analysis-platform-profiles.csv) and the [data atlas](descriptions-data.html) describe the selected portfolios. Components are mean weighted cue scores; the discretion-term score is max(0, 1 − 0.25 × distinct configured phrases), not a no-flag share. These lexical descriptions do not validate scenario-level determinacy.", "",
        "## Activity association", "", *supplementary_model_lines(models), "", "## Terminal-error diagnostic", "",
    ]
    if not error_models.empty:
        lines.append(_estimate(_records(error_models)[0], "family-clustered SE") + ". This last-trade Kalshi diagnostic lacks a common forecast horizon; a null is not equivalence.")
    else:
        lines.append("Not estimable on the available final analysis rows.")
    lines.extend(["", "## Dormant price panel", "", f"{len(panel_summary)} saved pair summaries remain. Matched-model rows: {len(matched_models)}. There are no qualifying synchronized-price observations. The retained `bad72f8883` cache and alternate `627b27c83f-interval-max` contain different pair inventories; the alternate third pair remains eligible, so prior three-to-two attrition was not caused by current eligibility.", "", "All existing model rows are retained in [analysis-market-models.csv](tables/analysis-market-models.csv), with formula, covariance, sample size and confidence intervals. These exploratory values are unadjusted for multiple comparisons. Figures of score–volume bins use unclustered descriptive mean intervals, separate from preferred family-clustered model inference."])
    _write_lines(path, lines)


def write_research_summary(path: Path, contracts: pd.DataFrame, models: pd.DataFrame, error_models: pd.DataFrame, matches: pd.DataFrame, panel_summary: pd.DataFrame, matched_models: pd.DataFrame, cases: pd.DataFrame, profiles: pd.DataFrame, coherence: pd.DataFrame) -> None:
    """Keep a concise evidence handoff aligned with the concept-led manuscript."""

    counts = matches.match_label.value_counts() if not matches.empty else pd.Series(dtype=int)
    lines = [
        "# Same Future, Different Claim", "", *_opening_lines(cases),
        "## Question and organizing concepts", "",
        "The paper audits what qualifies for payment, how much pays and which institutional inputs are still required. Payoff divergence is a difference in amounts in a specified relevant scenario. Written-rule determinacy asks whether the stated information and rule version fix one payout. The dimensions overlap and are not a validated taxonomy or an estimate of causal mechanisms.", "",
        "## Observed exhibits", "", *case_exhibit_lines(cases, observed_only=True),
        "Full sources and chronology: [casebook](REPRESENTATION_CASEBOOK.md). The new suit read is documented in [P2_OUTCOME.md](paper-revision/2026-10-15-01/P2_OUTCOME.md).", "",
        "## Interpretation and literature", "",
        "The contribution concerns eligibility for a specified common forecast benchmark. The main manuscript engages Wolfers–Zitzewitz, Wand–Weber, Goh and colleagues, Recker and colleagues, Eriksson–Öhlund, and close semantic-alignment/adjudication work. The literature chapter explains their arguments; source-access qualifications are retained in the revision evidence record.", "",
        "## Selected-portfolio text context", "", *sample_limit_lines(contracts), "", *platform_profile_lines(profiles), "",
        f"Matching retains {int(counts.get('high_confidence', 0))} high-confidence candidates, {int(counts.get('probable', 0))} probable candidates and {int(counts.get('rejected', 0))} rejected rows. These retrieval labels do not establish payoff equivalence.", "",
        "## Supplementary estimates and limits", "", *supplementary_model_lines(models), "", *coherence_status_lines(cases, coherence), "",
        "Pooling/scoring one forecast target and exact offsetting each require a justified claim relation. Other comparisons and useful hedges can concern different claims. No prevalence, trader misunderstanding, manipulation, causal price effect or holder-cash-flow claim is established. See the [manuscript](PAPER_OUTLINE.md) and [supplement](SUPPLEMENTARY_ANALYSIS.md).",
    ]
    _write_lines(path, lines)


def write_research_status(path: Path, contracts: pd.DataFrame, models: pd.DataFrame, cases: pd.DataFrame, profiles: pd.DataFrame, coherence: pd.DataFrame) -> None:
    """Write the current revision handoff while retaining persistent history elsewhere."""

    lines = [
        "# Research Status", "", f"Updated {date.today().isoformat()} under approved November 30 execution of the November 25 plan, P1–P6.", "", *_opening_lines(cases),
        "## Main interpretation", "",
        "The documentary audit distinguishes qualifying conditions, payout amounts and required institutional inputs. The [observed exhibits](REPRESENTATION_CASEBOOK.md) are re-audited against their supplied fields before publication. The suit extension concerns one contract; it supplies no pairwise relation or demonstrated institutional incompleteness. Historical proposal/finality logs remain unavailable. The presidential interruption witness is withheld because governing-version coverage is incomplete.", "", *coherence_status_lines(cases, coherence),
        "## Sample and measurement", "", *sample_limit_lines(contracts), "", *platform_profile_lines(profiles),
        "## Supplementary association", "", *supplementary_model_lines(models),
        "## Approved scope and remaining evidence", "",
        "The approved November implementation uses a versioned crosswalk, a certified rank comparison and dated election product filings. The five figures and three article tables are regenerated with the article. The historical rule and price limits remain material.",
        "Read the [manuscript](PAPER_OUTLINE.md), the [November revision](paper-revision/2026-11-30-01/REVISION_SUMMARY.md) and the [research log](research-log.md).",
    ]
    _write_lines(path, lines)


def write_paper_outline(
    path: Path,
    contracts: pd.DataFrame,
    models: pd.DataFrame,
    cases: pd.DataFrame,
    profiles: pd.DataFrame,
    matches: pd.DataFrame | None = None,
) -> None:
    """Publish the dated article and its exhibits together after replaying its evidence."""

    audited = add_claim_relations(cases) if not cases.empty else cases
    required = {
        "hilton-first-vs-advance",
        "khamenei-death-allocation",
        "suit-adjudication-episode",
        "minerals-observed-chronology",
    }
    figdir, tabledir = path.parent / "figures", path.parent / "tables"
    figdir.mkdir(parents=True, exist_ok=True)
    tabledir.mkdir(parents=True, exist_ok=True)
    figure_names = ("concepts", "ranks", "amounts", "timeline", "mechanism")
    table_names = ("crosswalk", "california", "timeline", "selection", "scholarship", "eligibility")
    try:
        selected = audited.loc[audited.case_id.isin(required)] if not audited.empty else audited
        if (
            len(selected) != 4
            or set(selected.case_id) != required
            or not selected.claim_relation_validated.all()
        ):
            raise ValueError("the four original case records require review")
        if contracts.platform.value_counts().to_dict() != {"Kalshi": 12251, "Polymarket": 7249}:
            raise ValueError("the two portfolio denominators changed")
        expected_estimates = {
            "cohort_exposure_adjusted": (-0.1243, -0.2048, -0.0438, 19500),
            "within_family_kalshi": (-0.0753, -0.2366, 0.0861, 6345),
            "within_family_polymarket": (-0.0445, -0.1218, 0.0327, 519),
        }
        for name, expected in expected_estimates.items():
            fitted = _model_record(models, name)
            fields = ("coefficient", "ci_lower", "ci_upper", "n")
            if fitted is None or tuple(round(_value(fitted, k), 4) for k in fields) != expected:
                raise ValueError(f"the supplementary estimate or interval for {name} differs")
            if name == "cohort_exposure_adjusted" and round(_value(fitted, "std_error"), 4) != 0.0411:
                raise ValueError("the family-clustered standard error differs")
        records = verified_records()
        if matches is None:
            matches = pd.read_csv(BUNDLE / "matching-high-confidence.csv", dtype=str)
        crosswalk, ranks, timeline = benchmark_tables(matches, records)
        if (
            len(crosswalk) != 11
            or crosswalk.earlier_inventory.sum() != 9
            or len(crosswalk[["kalshi_event", "gamma_event"]].drop_duplicates()) != 5
            or not crosswalk.kalshi_recorded.eq(crosswalk.gamma_implied).all()
            or ranks[["rank", "first_recorded", "advance_implied"]].values.tolist()
            != [[2, 0, 1], [3, 0, 0]]
        ):
            raise ValueError("the crosswalk or certified-rank comparison differs")
    except (OSError, KeyError, ValueError) as error:
        _write_lines(
            path,
            [
                "# Forecast benchmark assessment",
                "",
                f"Manuscript withheld pending evidence review because {error}.",
            ],
        )
        _write_lines(
            path.parent / "BENCHMARK_SUPPLEMENT.md",
            [
                "# Documentary supplement",
                "",
                f"Supplement withheld pending evidence review because {error}.",
            ],
        )
        for name in figure_names:
            fig = figdir / f"note-{name}.svg"
            if fig.exists():
                withheld_figure(fig)
        for name in table_names:
            table = tabledir / f"note-{name}.csv"
            if table.exists():
                table.write_text("status\nwithheld pending evidence review\n")
        return

    template = Path(__file__).resolve().parents[1] / "templates" / "research-note.md"
    manuscript = template.read_text(encoding="utf-8")
    conceptual_schematic(figdir / "note-concepts.svg")
    rank_schedule(ranks, figdir / "note-ranks.svg")
    case_amounts(selected, figdir / "note-amounts.svg")
    nj_timeline(timeline, figdir / "note-timeline.svg")
    benchmark_mechanism(crosswalk, figdir / "note-mechanism.svg")
    for name, frame in (("crosswalk", crosswalk), ("california", ranks), ("timeline", timeline)):
        frame.to_csv(tabledir / f"note-{name}.csv", index=False)
    for name, table in zip(
        table_names[3:], re.findall(r"(?:^\|.*\n)+", manuscript, re.M), strict=True
    ):
        lines = table.splitlines()
        cells = [[c.strip() for c in line.strip("|").split("|")] for line in [lines[0], *lines[2:]]]
        pd.DataFrame(cells[1:], columns=cells[0]).to_csv(tabledir / f"note-{name}.csv", index=False)
    supplement = template.with_name("research-note-supplement.md").read_text(encoding="utf-8")
    headings = ["Kalshi ID and Gamma ID", "YES amounts (K / P)", "Earlier inventory", "Clause affecting reuse"]
    schedule = ["| " + " | ".join(headings) + " |",
                "|:-----------------------|:-----------|:---------|:-----------------------------------|"]
    for row in crosswalk.itertuples():
        prior = "Yes" if row.earlier_inventory else "Current only"
        schedule.append(f"| {row.kalshi_id} / {row.gamma_id} | {row.kalshi_recorded:g} / "
                        f"{row.gamma_implied:g} | {prior} | {row.rule_comparison} |")
    (path.parent / "BENCHMARK_SUPPLEMENT.md").write_text(
        supplement.replace("{{CROSSWALK}}", "\n".join(schedule)), encoding="utf-8"
    )
    path.write_text(manuscript, encoding="utf-8")


def write_claim_confidence(path: Path, models: pd.DataFrame, cases: pd.DataFrame, profiles: pd.DataFrame) -> None:
    """Regenerate the twenty original claim IDs with their approved dispositions."""

    preferred = _model_record(models, "cohort_exposure_adjusted")
    volume = "Not estimable" if preferred is None else f"β={_value(preferred, 'coefficient'):.4f}, family-clustered 95% CI [{_value(preferred, 'ci_lower'):.4f}, {_value(preferred, 'ci_upper'):.4f}], n={int(_value(preferred, 'n')):,}"
    dispositions = [
        (1, "First place versus advancement", "Hilton supplies archived NO/$0 versus resolved YES; supplementary Steyer second-place witness remains hypothetical. Source-scoped audit gates each case; historical governing coverage remains qualified."),
        (2, "Call versus inauguration", "WITHHELD: the presidential interruption witness requires governing-specification versions covering death and accelerated resolution."),
        (3, "Fed quantization", "12.5-bp counterfactual conditional on literal wording and other operative clauses; no realized unusual-rate case established."),
        (4, "Announcement versus signature", "Minerals chronology records YES/YES; separate YES/NO witness concerns dates, scope and milestones together."),
        (5, "Announcement versus first departure", "Trump witness remains hypothetical with competing leaders and death-price exception; no global binary relation."),
        (6, "Suit category and adjudication", "Creator updates acknowledge a May 29 dispute and a July 1 reporting-consensus clarification; pinned protocol state corroborates NO. Individual dispute reasons and a complete historical log chronology remain unverified."),
        (7, "Portfolio text descriptions", "Corrected literal components describe selected rule text; independent human scale validation is absent."),
        (8, "Composition reversal", "WITHDRAWN: bounded parser corrections eliminate the old overall/within-stratum reversal; no replacement institutional ranking."),
        (9, "Threshold and family composition", "Corrected flag shares and API-family descriptions are sample context; granularity differs between platforms."),
        (10, "Pooled activity association", volume + "; supplementary selected-portfolio association."),
        (11, "Within-family identification", "Existing diagnostics retain a residual-score SD distinct from the pooled scale; inspect final model table rather than reusing old values."),
        (12, "Subgroup activity estimates", "Exploratory supplementary coefficients; different significance levels do not establish heterogeneity."),
        (13, "Temporal activity stability", "Existing period models are exploratory descriptions; no preregistered holdout or new interaction grid."),
        (14, "Terminal-error association", "Supplementary Kalshi last-trade diagnostic lacks a common horizon; no accuracy advantage or equivalence established."),
        (15, "Generalization and cause", "Volume-selected, retrospective portfolios and family concentration prevent causal or market-wide interpretation."),
        (16, "Expected-payout identity", "Elementary background under any common distribution; fractional amounts matter. Khamenei separately records 45c versus YES, with differing deadlines and possible reimbursements."),
        (17, "Interface comparability", "Untested proposal to display qualifying conditions and payout amounts; no behavioral effect measured."),
        (18, "Logical probability restrictions", "Mathematical background for complete determinate binary relations; fractional/adjudicated exceptions require qualifications."),
        (19, "Written-rule determinacy", "Conditional on stated scenario information and rule version. Later adjudication may define one eventual outcome."),
        (20, "Observed price-coherence test", "Not estimable: no qualifying synchronized-price observations; missing excess is insufficient evidence."),
    ]
    audited = add_claim_relations(cases) if not cases.empty else cases
    required_cases = {
        1: "hilton-first-vs-advance", 2: "election-call-vs-inauguration",
        3: "fed-quantization-convention", 4: "minerals-observed-chronology",
        5: "leader-announcement-vs-departure", 6: "suit-adjudication-episode",
        16: "khamenei-death-allocation",
    }
    for index, (identifier, label, _disposition) in enumerate(dispositions):
        if identifier in required_cases:
            selected = audited.loc[audited.case_id.eq(required_cases[identifier])] if not audited.empty else audited
            if selected.empty or not bool(selected.claim_relation_validated.all()):
                dispositions[index] = (identifier, label, "Case assertion withheld: verified operative inputs are unavailable or changed; re-audit required.")
    lines = ["# Claim confidence and disposition", "", f"Updated {date.today().isoformat()} under approved November 30 execution of the November 25 plan, P1–P6. Claim IDs preserve the former overview; row counts denote exhibits rather than independent mechanisms.", "", "| ID | Claim | Current evidence and boundary |", "|---:|---|---|"]
    lines.extend(f"| {identifier} | {label} | {disposition} |" for identifier, label, disposition in dispositions)
    lines.extend(["", f"The generated case matrix contains {len(cases)} exhibits. Numerical profiles and covariance rows are regenerated from final data. Code tests establish parser/pipeline behavior; they supply no human construct reliability.", "", "Evidence: [casebook](REPRESENTATION_CASEBOOK.md), [model table](tables/analysis-market-models.csv), [profiles](tables/analysis-platform-profiles.csv), [supplementary analysis](SUPPLEMENTARY_ANALYSIS.md)."])
    _write_lines(path, lines)
