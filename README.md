# Which Outcome Did the Market Forecast?

The current paper is an ISR methodological Research Note on when an exchange price can be scored against an external outcome. It traces contract rules, independently recorded events and the evidence for normalized YES amounts. The California advancement benchmark, the eleven-pair crosswalk and the New Jersey chronology provide three applications. Written-rule determinacy is defined conditional on a version and the facts and institutional inputs available for applying it.

The [double-spaced ISR copy](output/paper-revision/2026-11-30-01/MANUSCRIPT-ISR.pdf) places the exhibits at the end. Read the [November 30 manuscript with inline exhibits](output/paper-revision/2026-11-30-01/MANUSCRIPT.pdf), [documentary supplement](output/paper-revision/2026-11-30-01/SUPPLEMENT.pdf) or [revision summary](output/paper-revision/2026-11-30-01/REVISION_SUMMARY.md). The [current Markdown](output/PAPER_OUTLINE.md), [documentary supplement source](output/BENCHMARK_SUPPLEMENT.md), [casebook](output/REPRESENTATION_CASEBOOK.md) and [documentary replication package](_bundle/research-note/README.md) are available independently of the local cycle archive. The November 25 empirical, theory and data reviews and plan remain in their [review directory](output/paper-revision/2026-11-25-01/REVISION_PROMPT_PLAN.md).

The selected portfolio contains 19,500 contracts. A historical sports filter excluded some nonsports contracts during acquisition. The exact rejected/overflow split is unrecoverable. The rule-text index describes features of those portfolios, with family-clustered inference for the preferred volume association.

The local, Git-ignored `slides/` folder contains an English manuscript talk based on the
FU PowerPoint template: 20 main slides, seven appendix slides, speaker notes and
reusable SVG/PDF conceptual figures. Open `slides/manuscript-research-talk.pptx` or
the accompanying PDF; `slides/README.txt` documents sources and reproduction.

Open the [descriptive data atlas](output/descriptions-data.html) in a browser for sample
summaries, six informative graphs, outcome-evidence tables, construct definitions and a
filterable case inventory. Charts and styling are embedded for offline reading. CSV
downloads, standalone SVG graphs and source links use adjacent repository files.
Rebuild it from the retained processed archives without acquisition or model fitting:

```bash
uv run python3 main.py describe
```

## Reproduce the approved revision from restored archives

Use the existing `pyproject.toml` and lockfile with [uv](https://docs.astral.sh/uv/). Raw data are local and Git-ignored. No network calls are required for these commands:

```bash
uv sync --dev
uv run python3 main.py preprocess --retrieval-date 2026-09-10
uv run python3 main.py match
uv run python3 main.py anecdotes --retrieval-date 2026-09-10 \
  --case-evidence _bundle/research-note/case-source-bundle.json
uv run python3 main.py panel --retrieval-date 2026-09-10 \
  --history-snapshot data/raw/matched-price-histories-2026-09-10-bad72f8883-interval-max.json
uv run python3 main.py analyze
uv run python3 main.py describe
python3 templates/render-note.py output/paper-revision/2026-11-30-01
uv run pytest -q tests/test_acquisition.py tests/test_preprocessing.py tests/test_taxonomy.py
uv run pytest -q tests/test_semantics.py tests/test_analysis.py
uv run pytest -q tests/test_anecdotes.py tests/test_coherence.py tests/test_reporting.py tests/test_descriptions.py tests/test_benchmarks.py
uv run pytest -q tests/test_matching.py tests/test_panel.py
uv run ruff check .
uv run mypy .
```

The explicitly selected history version reproduces the dormant retained pair inventory after clipping. The currently selected ID hash has no corresponding archive; using its default path fails rather than collecting fresh historical responses. The alternate `627b27c83f-interval-max` history has a third still-eligible pair and remains preserved. The anecdote bundle is derived from versioned official records and independent event sources preserved during the approved review, rather than a replacement metadata sample.

The manuscript consists of Markdown and SVG artifacts; there is no PDF/TeX build. `analyze` regenerates the paper, summary, status, confidence overview, supplementary note, tables and figures. It never rewrites the persistent [research log](output/research-log.md). `describe` refreshes the atlas from the current case matrix. Meaningful decisions and failed attempts are appended by the research agent. Each cycle's `pre-revision/` and `IMPLEMENTATION_BASELINE.json` preserve the corresponding old materials and SHA-256 hashes. This revision reruns anecdotes → analyze → describe; preprocess, match and the explicit archived panel need rerunning only when their inputs or logic change.

On Windows, use `uv run python` if `python3` resolves to the Store shim. Static checking targets the installed Python 3.12 interpreter and numerical-library stubs; Python 3.11 compatibility is not separately validated in this session. Project-wide mypy follows the repository’s Git exclusions for local slides and archives. It checks the documentary replay script, renderer and research tests.

## Acquisition and provenance

Only unauthenticated official Kalshi and Polymarket APIs feed the metadata pipeline. Named case records additionally cite independent event reporting and certified election results. The [suit evidence record](output/paper-revision/2026-10-15-01/P2_OUTCOME.md) preserves one public Polygon read and its historical-log HTTP-403 stop. Creator updates and current state do not reconstruct full historical finality or dispute reasons. API descriptions and fingerprint consistency do not certify all historically applicable governing specifications. Endpoint, selection, timestamp and outcome details, including explicit ET deadlines versus Gamma metadata times, are in [DATA_SOURCES.md](DATA_SOURCES.md).

`download` or `all` can acquire a new current-date sample when explicitly desired. An absent historical or future-date cache fails before network access. Cache reuse validates recorded selection parameters, including the Kalshi per-tier cap. New responses record `acquired_at_utc`; legacy `retrieved_at_date` labels remain readable without invented acquisition timestamps. Three market records and parent events attached to 287 Gamma records have September 11 updates under a September 10 wrapper. These clocks do not date a particular rule change.

The outcome schema separates recorded Kalshi binary results and scalar payouts from Polymarket endpoint-price inference and final-status evidence. Original intraday history timestamps and fill ages survive daily aggregation. Neither closure fields nor daily bucket labels prove synchronized-price freshness. No optional `coherence-price-observations.csv` has been supplied or collected.

## File structure

```text
main.py                  # controller and explicit cached-stage dispatch
views.py                 # deterministic vector figures
description_views.py     # offline HTML data atlas and descriptive CSV/SVG exports
templates/               # article and supplement, PDF export and offline atlas
src/
  benchmarks.py          # versioned crosswalk, rank comparison and chronology
  config.py              # paths, immutable-cache and acquisition-date guards
  kalshi.py              # official Kalshi metadata acquisition/cache validation
  polymarket.py          # official Polymarket metadata acquisition/cache validation
  taxonomy.py            # reason-coded substantive sports classification
  preprocessing.py       # normalized rows, outcome/exposure/attrition ledgers
  semantics.py           # literal text cues and exploratory specificity index
  matching.py            # phenomenon retrieval and claim candidate screening
  panel.py               # clipped source histories, daily buckets and fill ages
  anecdotes.py           # versioned cases and complete-input assertion audits
  coherence.py           # guarded binary-relation/price diagnostics
  analysis.py            # selected-portfolio supplementary models and profiles
  reporting.py           # generated case-led manuscript and companion outputs
docs/                    # constructs, decisions and historical source audit
tests/                   # focused deterministic tests; no network or LLM calls
data/raw/                # immutable restored official API snapshots (ignored)
data/processed/          # reproducible derived tables (ignored)
output/tables/           # generated evidence, analysis and audit tables
output/figures/          # deterministic SVG figures
output/descriptions-data.html # standalone descriptive atlas (main.py describe)
output/paper-revision/   # approval, reviews, case evidence and preservation archive
work/                    # intermediate implementation diagnostics (ignored)
logs/                    # timestamped pipeline logs (ignored)
```

## Main outputs and interpretation

- `preprocessing-normalization-ledger.csv`, `preprocessing-outcome-ledger.csv` and `preprocessing-exposure-ledger.csv`: reconcile retained rows and evidence categories.
- `representation-case-matrix.csv`: supplied operative inputs, source roles, hypothetical/observed labels, payouts and audit eligibility. Changed inputs block stale assertions; historical governing-rule coverage remains qualified.
- `analysis-platform-profiles.csv`: literal components and threshold-stratified exploratory composite descriptions.
- `analysis-market-models.csv`: existing specifications, exact preferred family-clustered row and same-formula HC3 comparison, confidence intervals and sample sizes.
- `coherence-case-diagnostics.csv` and `coherence-panel-readiness.csv`: explicit missing-evidence gates. Missing excess means not estimable.

The portfolios are purposive and selected by volume; categories and family units differ by platform. The index lacks independent human construct validation. Case evidence establishes existence and distinctions, without population prevalence, trader understanding, causal effects, manipulation findings or account-level redemption audits. Account reimbursements and contract settlement amounts are separate. Interface recommendations are untested proposals. Deferred work O1–O4 requires separate approval.
