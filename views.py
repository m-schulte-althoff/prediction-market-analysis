"""Paper-oriented tables and figures."""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.figure import Figure

PLATFORM_COLORS = {"Kalshi": "#335C81", "Polymarket": "#D1495B"}


def platform_rule_profiles(profiles: pd.DataFrame, path: Path) -> None:
    """Compare raw rule components and show how portfolio mix affects the composite."""

    figure, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    components = [
        "source_specificity",
        "temporal_specificity",
        "outcome_definition",
        "edge_completeness",
        "discretion_clarity",
    ]
    strata = ["all", "no_threshold_flag", "threshold_flag"]
    for platform, group in profiles.groupby("platform", sort=True):
        overall = group.loc[group.stratum == "all"].iloc[0]
        axes[0].plot(
            [overall[component] for component in components],
            np.arange(5),
            "o-",
            label=platform,
            color=PLATFORM_COLORS.get(str(platform)),
        )
        ordered = group.set_index("stratum").reindex(strata)
        axes[1].plot(
            np.arange(3),
            ordered.mean_determinacy,
            "o-",
            label=platform,
            color=PLATFORM_COLORS.get(str(platform)),
        )
    axes[0].set(
        yticks=np.arange(5),
        yticklabels=[
            "Authority/source cues", "Date/time cues", "Definition/threshold cues",
            "Edge-clause cues", "Discretion-term score",
        ],
        xlim=(0, 1.05),
        xlabel="Mean weighted text cue score (0–1)",
        title="Different literal rule-text cues",
    )
    axes[0].invert_yaxis()
    axes[1].set(
        xticks=np.arange(3),
        xticklabels=["Overall", "No threshold\nflag", "Threshold\nflag"],
        ylim=(0, 1),
        ylabel="Exploratory text specificity index (0–1)",
        title="Composite within threshold-flag strata",
    )
    for axis in axes:
        axis.grid(alpha=0.2)
        axis.legend(frameon=False)
    figure.text(
        0.5,
        0.01,
        "Purposive sampled portfolios; threshold flags are text proxies, "
        "not validated contract types.",
        ha="center",
        fontsize=9,
    )
    figure.tight_layout(rect=(0, 0.05, 1, 1))
    _finish(figure, path)


def _finish(figure: Figure, path: Path) -> None:
    """Save a tightly bounded vector graphic and close its figure."""

    path.parent.mkdir(parents=True, exist_ok=True)
    # Stable SVG identifiers and no wall-clock metadata make regenerated figures reproducible.
    titles = {
        "note-concepts": "From a public history to a benchmark label or a claim amount",
        "note-ranks": "First place and advancement by untied finishing rank",
        "note-amounts": "Recorded and implied YES amounts for four documentary cases",
        "note-timeline": "New Jersey rule versions, election, closure, settlement and oath",
        "note-mechanism": "Exact-six and threshold claims across four possible histories",
    }
    note = path.stem in titles
    with plt.rc_context(
        {
            "svg.hashsalt": path.name,
            "svg.fonttype": "none" if note else plt.rcParams["svg.fonttype"],
        }
    ):
        figure.savefig(
            path,
            format=path.suffix.removeprefix("."),
            bbox_inches="tight",
            metadata=({"Date": None, "Title": titles[path.stem]} if note else {"Date": None})
            if path.suffix.lower() == ".svg"
            else None,
        )
    plt.close(figure)
    if path.suffix.lower() == ".svg":
        lines = path.read_text(encoding="utf-8").splitlines()
        normalized = "\n".join(line.rstrip() for line in lines)
        path.write_text(normalized + "\n", encoding="utf-8")


def _note_canvas(height: float) -> tuple[Figure, Axes]:
    """Use one full-width publication canvas with readable, embedded vector text."""

    figure, axis = plt.subplots(figsize=(6.45, height))
    figure.subplots_adjust(left=0.02, right=0.98, top=0.96, bottom=0.04)
    axis.set(xlim=(0, 1), ylim=(0, 1))
    axis.axis("off")
    return figure, axis


def _note_text(
    axis: Axes,
    x: float,
    y: float,
    value: str,
    *,
    size: float = 10,
    bold: bool = False,
    align: str = "left",
    color: str = "#243746",
) -> None:
    """Place a direct label in the figure's fixed coordinate system."""

    axis.text(
        x,
        y,
        value,
        ha=align,
        va="center",
        color=color,
        fontsize=size,
        fontweight="bold" if bold else "normal",
        linespacing=1.28,
    )


def withheld_figure(path: Path) -> None:
    """Replace a previously published exhibit if its inputs fail the audit."""

    fig, axis = _note_canvas(1)
    _note_text(axis, 0.04, 0.5, "Exhibit withheld pending source review.")
    _finish(fig, path)


def conceptual_schematic(path: Path) -> None:
    """Distinguish determining one claim from comparing that claim with a benchmark."""

    fig, axis = _note_canvas(3.55)
    dark, teal = "#243746", "#00675f"
    _note_text(
        axis, 0.02, 0.94, "One public history, two objects of measurement", size=12, bold=True
    )
    for x, name in ((0.02, "Evaluator"), (0.54, "Exchange and resolver")):
        _note_text(axis, x, 0.78, name, size=10, bold=True, color=teal)
        axis.plot([x, x + 0.43], [0.73, 0.73], color=teal, lw=1.1)
    _note_text(axis, 0.02, 0.64, "Benchmark definition", bold=True)
    _note_text(axis, 0.54, 0.64, "Contract version", bold=True)
    _note_text(
        axis,
        0.02,
        0.52,
        "Select an achievement and a horizon.\nApply the benchmark to public facts.",
        size=9.0,
    )
    _note_text(
        axis,
        0.54,
        0.52,
        "Apply clauses to admissible evidence.\nObtain any required authorized judgment.",
        size=9.0,
    )
    for x in (0.12, 0.63):
        axis.annotate(
            "", (x, 0.349), (x, 0.431), arrowprops={"arrowstyle": "->", "lw": 1.15, "color": dark}
        )
    _note_text(axis, 0.02, 0.30, "Binary outcome to score", bold=True)
    _note_text(axis, 0.54, 0.30, "Amount payable to YES", bold=True)
    _note_text(axis, 0.54, 0.21, "Is the amount fixed?  Written-rule determinacy",
               size=8.6, color=teal)
    axis.plot([0.038, 0.038, 0.97, 0.97], [0.23, 0.12, 0.12, 0.17], color="#566d74", lw=0.9)
    _note_text(
        axis,
        0.50,
        0.040,
        "Is the claim eligible for scoring against this label across relevant histories?",
        size=9.0,
        bold=True,
        align="center",
    )
    _finish(fig, path)


def rank_schedule(ranks: pd.DataFrame, path: Path) -> None:
    """Plot the two rule schedules by untied rank, marking certified shared observations."""

    fig, axis = plt.subplots(figsize=(6.45, 2.85))
    fig.subplots_adjust(left=0.23, right=0.95, top=0.75, bottom=0.22)
    for i, (name, trigger) in enumerate((("Finish first", 1), ("Advance", 2))):
        y = 1 - i
        for rank in (1, 2, 3, 4):
            positive = rank <= trigger
            axis.scatter(
                rank,
                y,
                s=580,
                marker="s",
                facecolor="#17675e" if positive else "white",
                edgecolor="#48606b",
                linewidth=1.05,
                zorder=2,
            )
            axis.text(
                rank,
                y,
                str(int(positive)),
                ha="center",
                va="center",
                size=11,
                color="white" if positive else "#263b47",
                fontweight="bold",
            )
        axis.text(0.63, y, name, ha="right", va="center", fontsize=11, fontweight="bold")
    for record in ranks.to_dict("records"):
        rank = int(record["rank"])
        axis.text(
            rank,
            1.62,
            str(record["candidate"]).split()[-1],
            ha="center",
            size=10,
            fontweight="bold",
        )
        axis.plot([rank, rank], [1.23, 1.52], color="#4d646e", ls=":", lw=1.15)
    axis.set(
        xlim=(0.5, 4.52),
        ylim=(-0.40, 1.78),
        yticks=[],
        xticks=[1, 2, 3, 4],
        xticklabels=["1st", "2nd", "3rd", "4th or lower"],
        xlabel="Finishing rank on the ordinary, untied schedule",
    )
    axis.tick_params(length=0, pad=2)
    for spine in axis.spines.values():
        spine.set_visible(False)
    fig.text(0.02, 0.94, "YES amount per $1 claim", size=11, weight="bold", color="#243746")
    _finish(fig, path)


def case_amounts(cases: pd.DataFrame, path: Path) -> None:
    """Place direct, implied and protocol-corroborated amounts on the same unit scale."""

    fig, axis = _note_canvas(3.38)
    indexed = cases.set_index("case_id").to_dict("index")
    levels = [
        ("hilton-first-vs-advance", "California primary", "First place / advancement"),
        ("khamenei-death-allocation", "Leader departure", "Death allocation / loss of office"),
        ("minerals-observed-chronology", "Minerals agreement", "March agreement / April signature"),
        ("suit-adjudication-episode", "Suit classification", "Reporting consensus"),
    ]
    first, last = 0.47, 0.934
    _note_text(axis, 0.018, 0.95, "Final YES amounts on a common scale", size=12, bold=True)
    _note_text(axis, 0.018, 0.855, "Claim A / claim B", size=9.2, bold=True)
    _note_text(axis, first, 0.855, "Amount per unit claim", size=9.2, bold=True)
    for i, (key, name, detail) in enumerate(levels):
        y = 0.72 - i * 0.16
        _note_text(axis, 0.018, y, name, size=9.7, bold=True)
        _note_text(axis, 0.018, y - 0.057, detail, size=8.2)
        row = indexed[key]
        a = float(row["observed_settlement_a"])
        b = float(row["observed_settlement_b"]) if key != "suit-adjudication-episode" else None
        axis.plot([first, last], [y, y], color="#d0d9d9", lw=1, ls=":")
        if b is not None:
            axis.plot(
                [first + (last - first) * a, first + (last - first) * b],
                [y, y],
                color="#819994",
                lw=2.2,
            )
        for side, amount in (("a", a), ("b", b)):
            if amount is None:
                continue
            x = first + (last - first) * amount
            coincident = b is not None and a == b
            offset = (0.025 if side == "a" else -0.025) if coincident else 0
            direct = row[f"{side}_platform"] == "Kalshi"
            marker = "D" if b is None else "s" if direct else "o"
            axis.plot(
                x,
                y + offset,
                marker=marker,
                ms=6.9,
                mfc="#263b47" if direct else "white",
                mec="#224948",
                mew=1.1,
            )
            if not coincident or side == "a":
                _note_text(
                    axis, x, y + 0.066, format(amount, ".2f"), size=9.1, bold=True, align="center"
                )
    _note_text(
        axis,
        0.018,
        0.057,
        "■  Kalshi settlement       ○  Resolved Gamma endpoint       ◇  Endpoint and protocol",
        size=8.4,
    )
    _finish(fig, path)


def nj_timeline(events: pd.DataFrame, path: Path) -> None:
    """Keep legal versions, venue timestamps and public events on distinct dated lanes."""

    fig, axis = _note_canvas(3.8)
    source_x = {"rule": 0.37, "venue": 0.61, "event": 0.85}
    for typ, name in (
        ("rule", "Product rules"),
        ("venue", "Venue record"),
        ("event", "Public event"),
    ):
        _note_text(axis, source_x[typ], 0.94, name, align="center", size=10, bold=True)
        axis.plot([source_x[typ]] * 2, [0.13, 0.89], c="#c5cece", lw=0.7)
    _note_text(axis, 0.025, 0.94, "Date", size=10, bold=True)
    dates = events.copy()
    dates["day"] = pd.to_datetime(dates.date.str[:10])
    labels = {
        "Original filing": "Original terms",
        "Acceleration takes effect": "Media option\neffective",
        "General election": "Election day",
        "Gamma closure": "Gamma closes",
        "Kalshi settlement": "Kalshi settles",
        "Sherrill sworn in": "Swearing-in",
        "Waiting period removed in later filing": "48-hour wait\nremoved",
    }
    for i, row in enumerate(dates.sort_values("day").to_dict("records")):
        y = 0.83 - 0.112 * i
        _note_text(axis, 0.025, y, row["day"].strftime("%d %b %Y"), size=9.2)
        axis.plot([0.24, 0.975], [y, y], c="#dee3e3", ls=":", lw=0.8, zorder=0)
        axis.text(
            source_x[str(row["source"])],
            y,
            labels[str(row["milestone"])],
            ha="center",
            va="center",
            size=8.8,
            linespacing=1.02,
            color="#183b41",
            bbox={"facecolor": "#f2f6f5", "edgecolor": "#9aabaa", "pad": 2},
        )
    _note_text(
        axis,
        0.025,
        0.037,
        "Settlement precedes inauguration by 74 days. The procedure used is unobserved.",
        size=8.3,
    )
    _finish(fig, path)


def benchmark_mechanism(crosswalk: pd.DataFrame, path: Path) -> None:
    """Contrast the same outcome check on the full stratum with a rule-level counterexample."""

    row = crosswalk.loc[crosswalk.gamma_id.eq("254580")].iloc[0]
    fig, axis = _note_canvas(3.60)
    _note_text(axis, 0.018, 0.935, "A. What an endpoint check observes", size=11.2, bold=True)
    n = len(crosswalk)
    agreements = int(crosswalk.kalshi_recorded.eq(crosswalk.gamma_implied).sum())
    for i in range(n):
        axis.plot(0.032 + 0.040 * i, 0.802, marker="o", ms=6.3, mfc="#316a64", mec="#244f4a")
    _note_text(
        axis, 0.515, 0.805, f"{agreements} of {n} retrieved pairs agree", size=9.6, bold=True
    )
    axis.plot([0.018, 0.98], [0.703, 0.703], color="#9dafb0", lw=0.8)
    _note_text(axis, 0.018, 0.622, "B. What the six-cut rules would pay", size=11.2, bold=True)
    xs = [0.56, 0.69, 0.82, 0.955]
    for x, ncuts in zip(xs, [4, 5, 6, 7], strict=True):
        _note_text(axis, x, 0.485, str(ncuts), size=10, bold=True, align="center")
    _note_text(axis, 0.018, 0.485, "Quarter-point units by the meeting", size=9.2)
    for y, title, values in (
        (0.355, "Exactly six in the calendar year", [row.kalshi_recorded, 0, 1, 0]),
        (0.225, "At least six by the meeting", [row.gamma_implied, 0, 1, 1]),
    ):
        _note_text(axis, 0.018, y, title, size=9.4, bold=True)
        for x, value in zip(xs, values, strict=True):
            axis.text(
                x,
                y,
                str(int(value)),
                ha="center",
                va="center",
                size=10.4,
                color="white" if value else "#263b47",
                weight="bold",
                bbox={
                    "boxstyle": "square,pad=.30",
                    "facecolor": "#17675e" if value else "#fff",
                    "edgecolor": "#506570",
                    "linewidth": 0.8,
                },
            )
    for x, label in ((xs[0], "observed"), (xs[-1], "separating\nhistory")):
        axis.plot([x, x], [0.105, 0.161], color="#4e6669", lw=0.85)
        _note_text(axis, x, 0.052, label, size=8.1, align="center", color="#00675f")
    _finish(fig, path)


def determinacy_distribution(contracts: pd.DataFrame, path: Path) -> None:
    """Plot determinacy distributions by platform."""

    figure, axis = plt.subplots(figsize=(7.5, 4.8))
    bins = np.linspace(0, 1, 22)
    for platform, group in contracts.groupby("platform", sort=True):
        axis.hist(
            group["determinacy_score"],
            bins=bins.tolist(),
            alpha=0.55,
            density=True,
            label=f"{platform} (n={len(group):,})",
            color=PLATFORM_COLORS.get(str(platform)),
        )
    axis.set(xlabel="Exploratory rule-text specificity index", ylabel="Density")
    axis.legend(frameon=False)
    axis.grid(axis="y", alpha=0.2)
    _finish(figure, path)


def determinacy_volume_bins(bins: pd.DataFrame, path: Path) -> None:
    """Plot mean within-platform volume by determinacy quintile."""

    figure, axis = plt.subplots(figsize=(7.5, 4.8))
    for platform, group in bins.groupby("platform", sort=True):
        axis.errorbar(
            group["determinacy_group"],
            group["mean_volume_z"],
            yerr=1.96 * group["se_volume_z"].fillna(0),
            marker="o",
            capsize=3,
            label=platform,
            color=PLATFORM_COLORS.get(str(platform)),
        )
    axis.axhline(0, color="#777777", linewidth=0.8)
    axis.set(
        xlabel="Tie-preserving text-index group (within platform)",
        ylabel="Mean standardized log volume (unclustered 95% interval)",
        xticks=range(1, int(bins["determinacy_group"].max()) + 1),
    )
    axis.legend(frameon=False)
    axis.grid(alpha=0.2)
    _finish(figure, path)


def divergence_disagreement(summary: pd.DataFrame, path: Path) -> None:
    """Plot near-close price disagreement against semantic divergence."""

    if summary.empty:
        path.unlink(missing_ok=True)
        return
    sample = summary.dropna(subset=["semantic_divergence", "mean_disagreement_30d"])
    if len(sample) < 6 or sample["semantic_divergence"].nunique() < 3:
        if path.exists():
            path.unlink()
        return
    figure, axis = plt.subplots(figsize=(7.5, 4.8))
    axis.scatter(
        sample["semantic_divergence"],
        sample["mean_disagreement_30d"],
        s=42,
        color="#5B4B8A",
        alpha=0.8,
    )
    if len(sample) >= 3 and sample["semantic_divergence"].nunique() > 1:
        coefficients = np.polyfit(
            sample["semantic_divergence"], sample["mean_disagreement_30d"], deg=1
        )
        x_values = np.linspace(
            sample["semantic_divergence"].min(), sample["semantic_divergence"].max()
        )
        axis.plot(x_values, np.polyval(coefficients, x_values), color="#D1495B")
    axis.set(
        xlabel="Semantic divergence",
        ylabel="Mean absolute probability disagreement, last 30 days",
    )
    axis.grid(alpha=0.2)
    _finish(figure, path)


def _wrap_question(value: str, width: int = 48) -> str:
    """Wrap a question for compact subplot titles."""

    return textwrap.fill(value, width=width, max_lines=2, placeholder=" …")


def price_trajectories(panel: pd.DataFrame, path: Path, maximum_events: int = 4) -> None:
    """Plot revealing paired price paths close to resolution."""

    if panel.empty:
        path.unlink(missing_ok=True)
        return
    ranking = (
        panel.groupby("underlying_event_id", sort=True)
        .agg(max_disagreement=("disagreement", "max"), observations=("timestamp", "size"))
        .query("observations >= 5")
        .sort_values("max_disagreement", ascending=False)
        .head(maximum_events)
    )
    if ranking.empty:
        path.unlink(missing_ok=True)
        return
    figure, axes = plt.subplots(len(ranking), 1, figsize=(9, 3.2 * len(ranking)), squeeze=False)
    for axis, event_id in zip(axes[:, 0], ranking.index, strict=True):
        group = panel.loc[panel["underlying_event_id"] == event_id].sort_values("timestamp")
        group = group.loc[group["days_to_close"].between(0, 180)]
        _plot_pair(axis, group)
    figure.tight_layout()
    _finish(figure, path)


def _plot_pair(axis: Axes, group: pd.DataFrame) -> None:
    """Plot one aligned matched pair on an existing axis."""

    axis.plot(group["timestamp"], group["kalshi_price"], label="Kalshi", color="#335C81")
    axis.plot(group["timestamp"], group["polymarket_price"], label="Polymarket", color="#D1495B")
    title = _wrap_question(str(group["kalshi_question"].iloc[0]))
    axis.set(title=title, ylabel="YES probability", ylim=(-0.03, 1.03))
    axis.grid(alpha=0.2)
    axis.legend(frameon=False, ncol=2, loc="best")
