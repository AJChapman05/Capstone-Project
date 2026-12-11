# Validation and AI Use

## Decision and evidence boundary

**User:** hypothetical buy-side long-only U.S. equity fund investment committee.  
**As of:** 2026-10-19. **Source cutoff:** 4:00 PM Eastern Time, 2026-10-19.  
**Historical input:** FY2025 in `data/historical/verified.json`, preserved across the forecast runs.  
**Forecast inputs:** student-judgment proposal in `data/assumptions/approved.json`.  
**Model:** `analysis.py`; current generated results: `outputs/forecast-base.json` and
`visible_output.json`.

All amounts in model statements are USD millions. Expenses/outflows are positive magnitudes;
non-operating income/(expense) is signed. Per-share valuation uses 1,140.0m basic common shares
outstanding as of 2026-07-23 because the latest eligible filing lacks adequate award-level data
for a defensible fully diluted count at the valuation date.

## Historical and market evidence

| Input | Source / ledger ID | Definition and treatment | Limitation |
|---|---|---|---|
| FY2025 historical statements | FY2025 Form 10-K, `H-*`, `data/historical/verified.json` | Filed consolidated figures and documented aggregations; income, balance sheet, and ending cash reconcile. | FY2021 had 53 weeks; some model buckets aggregate distinct reported balances. |
| Operating indicators | `O-STORE-25`, `O-STORE-LIC-25`, `O-COMP-25`, `O-SEG-25`, `O-SEG-Q4-25` | Starbucks definitions and fiscal periods preserved; FY2025 global comps −1%, transactions −2%, ticket +1%. | Model uses direct revenue growth because historical company-operated/licensed revenue components are unavailable. |
| Financing capacity | FY2026 Q3 Form 10-Q, `F-LIQ-CASH-2026Q3` to `F-DIV-2026Q3` | $3.0bn committed revolver; CP is backstopped by that same commitment; do not add capacities. | As of 2026-06-28; filing gives floating rate formula and maturity schedule, not forecast pricing or a minimum-cash target. |
| Valuation bridge | `V-CASH-2026Q3` through `V-SHARES-2026Q3` | Cash, short-term investments, debt excluding leases, leases, NCI, claims, other assets, and basic shares are shown separately. | Balance-sheet bridge is dated 2026-06-28; shares dated 2026-07-23. |
| Dated market price | `V-PRICE-2026-10-19` | Yahoo Finance `Close` $97.87 at 4:00 PM EDT; split-adjusted, not dividend-adjusted. | Financial Times shows $98.26. Conflict is unresolved; no final market-price-dependent conclusion. |

## Forecast and financing judgments

The challenge record documents each forecast assumption, evidence reference, rationale, alternative,
and range. WACC 9.0% and terminal growth 2.5% are provisional judgments; the grid tests 8%–10%
WACC and 2%–3% terminal growth. The financing policy sets a $1.0bn minimum year-end cash balance,
uses only the $3.0bn disclosed committed facility/CP backstop, and assumes 5.0% interest on policy
draws beginning the fiscal year after the draw. The rate and cash floor are not reported company
policies. Dividends and capex remain unchanged; no uncommitted accordion is modeled.

The policy covers the base case through FY2030 using $2.75bn cumulative draws, with about $245m
capacity remaining. It does not model refinancing maturities or post-2030 capacity. The low case
and the separate full-forecast 110%-of-base capex sensitivity exceed the $3.0bn limit and fail the
liquidity check. The locked one-year-only capex test documented below passes the base liquidity
check.

## Preserved initial result: negative cash without financing policy

Before adding the liquidity policy, the successful base run forecast ending cash of $1,611.2m,
$297.9m, **$(662.0)m**, **$(1,275.9)m**, and **$(1,578.7)m** in FY2026–FY2030. This result is
preserved here as a historical execution record. It was a model warning, not an articulation or
unit-test failure. It has not been hidden by the later policy run.

## Current executed validation

| Command / check | Actual result | Evidence / disposition |
|---|---|---|
| `python3 analysis.py --historical data/historical/verified.json --assumptions data/assumptions/approved.json --output outputs/forecast-base.json --visible-output visible_output.json` | **PASS — with visible liquidity failures** | Five forecast years produced. Base articulation and cash-flow-to-ending-cash ties pass; low/base/high minimum-cash checks all fail. |
| `PYTHONPYCACHEPREFIX=/tmp/fin43900-starbucks-pycache python3 -m unittest discover -s tests -v` | **PASS — 18 tests, 0 failures** | 11 synthetic tests and 7 verified-project tests, including D&A/FCFF, capex, financing-policy, articulation, and bridge checks. |
| Historical reconciliation | Pass | `test_historical_reconciliation`. |
| Five-year balance-sheet articulation | Pass | `test_five_year_balance_sheet_articulation`. |
| Cash-flow ending-cash tie | Pass | `test_cash_flow_to_cash_tie`. |
| DCF monotonicity and bridge | Pass | `test_dcf_monotonicity`, `test_enterprise_to_equity_bridge`. |
| Low-case liquidity | **Fail visibly** | `visible_output.json` → `scenario_minimum_cash_checks.low: false`. Low valuation is excluded from actionable comparison. |
| 110%-capex liquidity | **Fail visibly** | `outputs/forecast-base.json` → capex sensitivity high case has `minimum_cash_requirement_met: false`. |
| Clean cold run | Incomplete | Dependency installation failed in the fresh environment because package index resolution failed; see `docs/cold-run-log.md`. |
| Locked changed-input capex run | **PASS — executed and preserved** | Immutable pre-run snapshot `9611da6cb1b645b3e1d84ee6f1061bcf866d4094` (2026-10-19 22:57:12 -04:00); separate one-input configuration and both generated outputs are in `outputs/changed-input-record/`. Approved input and canonical base output remain unchanged. |

The pre-run prediction for a Year 1 capex +10% test is: “Changing only Year 1 Starbucks projected
capital expenditures upward by 10% should decrease Year 1 free cash flow because capex is a direct
FCFF cash outflow. Ending cash should decrease, subject to the model’s financing treatment. PP&E
should increase relative to the base case, and later-year depreciation may increase if the model
depreciates incremental capex within the forecast horizon. Enterprise value and equity value per
diluted share should decrease. The balance sheet and cash-flow tie checks should continue to pass.
I expect the committee action to remain unchanged unless the lower valuation range crosses the
project’s predeclared action threshold.” This was recorded before the test; the run and prediction
reconciliation are recorded below, including directions that did not match.

### Current computed values

Base EV is $17,469.8m, equity value -$1,048.0m, and implied value -$0.92 per basic common share.
Terminal value is 83.16% of EV. Causal low/base/high outputs are -$8.00 / -$0.92 / $12.78 per
common share; low/base/high liquidity checks are false/false/false in the current corrected run.
Generated base-case year-end cash is $1,000m, $627.1m, -$1,846.4m, -$4,004.0m, and -$5,870.4m for FY2026–FY2030. The approved $3.0bn facility, $1.0bn cash floor, and financing assumptions remain unchanged.
Base ending cash is $1,611.2m in FY2026 and $1,000m in each
FY2027–FY2030 year. Cumulative draws are $2,754.6m, ending debt is $18,829.4m, and FY2030 policy
interest is $118.2m. FCFF and EV are unchanged by financing flows under the current unlevered DCF;
projected draws are not included in the valuation-date debt bridge. This treatment understates
financing effects on equity value and remains a limitation.

## AI-use record

## Locked Changed-Input Record — Year 1 capex +10%

**Snapshot before test:** Git commit `9611da6cb1b645b3e1d84ee6f1061bcf866d4094`, created
2026-10-19 at 22:57:12 -04:00. The snapshot contains the approved input at
`data/assumptions/approved.json` and the pre-test `outputs/forecast-base.json`. The repository’s
Git root is the parent FIN 43900 workspace; this snapshot staged only `starbucks-project-1/`.

**Locked input design.** The canonical approved input was not edited. A separate test copy at
`outputs/changed-input-record/assumptions-capex-y1-plus10.json` changed only the first
`capex_pct_revenue` element. Old Year 1 input: **0.062 fraction of revenue (6.20%)**. New Year 1
input: **0.0682 fraction of revenue (6.82%)**, calculated as 0.062 × 1.10—not a 10 percentage-point
increase. The remaining four capex percentages and every other top-level assumption section are
identical to the approved file. Model-reported capex is USD millions.

**Commands.** Base case was run first, using the historical file and canonical assumptions, to
`outputs/changed-input-record/forecast-base.json` and
`outputs/changed-input-record/visible-base.json`. The changed case then used the same historical
file and the isolated test configuration, writing
`outputs/changed-input-record/forecast-capex-y1-plus10.json` and
`outputs/changed-input-record/visible-capex-y1-plus10.json`. Command form:

```text
python3 analysis.py --historical data/historical/verified.json --assumptions data/assumptions/approved.json --output outputs/changed-input-record/forecast-base.json --visible-output outputs/changed-input-record/visible-base.json
python3 analysis.py --historical data/historical/verified.json --assumptions outputs/changed-input-record/assumptions-capex-y1-plus10.json --output outputs/changed-input-record/forecast-capex-y1-plus10.json --visible-output outputs/changed-input-record/visible-capex-y1-plus10.json
PYTHONPYCACHEPREFIX=/private/tmp/fin43900-starbucks-pycache python3 -m unittest discover -s tests -v
```

The full test output is preserved at `outputs/changed-input-record/unit-test-output.txt`.

| Metric | Original locked base run | Original locked Year 1 capex +10% run | Historical result — not current |
|---|---:|---:|---|
| Year 1 capex assumption | 6.20% of revenue | 6.82% of revenue | Exact input values; only Year 1 changed. |
| Year 1 capex | $2,305.4328m | $2,535.97608m | +$230.54328m. |
| Year 1 FCFF | $1,477.5822m | $1,247.0389m | Decreased $230.54328m. |
| Year 1 ending cash | $1,611.1582m | $1,380.6149m | Decreased $230.54328m; remained above the $1,000m minimum, so no Year 1 draw was needed. |
| Year 1 net PP&E | $9,057.7653m | $9,288.3086m | Increased $230.54328m. |
| Year 1 total debt | $16,074.8m | $16,074.8m | Unchanged. At FY2030, debt was $18,829.4125m base versus $18,941.7587m changed; extra draws raised ending debt by $112.3462m. |
| Later-year D&A | FY2027–FY2030: $1,834.1975m / $1,895.3885m / $1,936.1678m / $1,962.8810m | $1,880.8825m / $1,932.1601m / $1,965.2174m / $1,985.8982m | Increased in each later year as higher opening PP&E raised modeled depreciation. |
| Enterprise value | $37,723.2542m | $37,850.8756m | Increased $127.6214m, contrary to the pre-run prediction. |
| Equity value | $19,205.4542m | $19,333.0756m | Increased $127.6214m; valuation-date bridge claims held fixed. |
| Per-common-share value | $16.8469 | $16.9588 | Increased $0.1120; model uses 1,140.0m basic shares. |
| Low/base/high case range | $9.9053 / $16.8469 / $30.8503 | $9.9053 / $16.9588 / $30.8503 | Low/high overrides were unchanged; low remains non-actionable because its liquidity check fails. |
| Base minimum-cash check | Pass; all five years meet floor | Pass; all five years meet floor | The low case still visibly fails; base and high pass in both runs. |
| Balance-sheet articulation | Pass; max absolute difference $1.1e-11m | Pass; max absolute difference $3.6e-12m | Also verified by the full project-specific tests. |
| Cash-flow-to-cash tie | Pass; max difference $0.0m | Pass; max difference $0.0m | Also verified by the full project-specific tests. |
| DCF monotonicity checks | Both pass | Both pass | Higher WACC lowers EV and higher terminal growth raises EV. |
| Committee action field | “No final committee action — draft model output only; market-price evidence remains unresolved.” | Same | No action change; model metadata does not automatically map a changed valuation into a committee action. |

**Original locked-run prediction reconciliation — historical only.** The lower Year 1 FCFF and ending cash, higher
Year 1 PP&E, higher later-year depreciation, and passing articulation/cash ties matched the
original prediction. The original lock is not a current result; see the 2026-11-23 corrected rerun above.

**Test result.** The repair-pass suite passed **18 tests, 0 failures**.

## Remaining limitations and review controls

- Week 3 published twelve-line case: unavailable in this project and no match was found in the workspace search. Precise missing material: the published instructor/course fixture, its twelve labeled lines, expected values, and course-workspace location. No fixture or values were invented; no case test was added.
- Resolve the Yahoo $97.87 / Financial Times $98.26 close conflict with a second timestamped regular-close source.
- Replace provisional WACC/terminal growth with a sourced, reproducible methodology and preserve sensitivity analysis.
- Revisit basic-share count and interim bridge balances when a later eligible filing or direct source is available.
- Model debt maturities/refinancing and financing costs consistently with FCFF and equity bridge.
- Reassess low-case and high-capex liquidity failure; no source-backed remedial financing/dividend/capex policy is approved.
- Complete clean cold run; see `docs/submission-gap-checklist.md`. The locked changed-input record is preserved above.

## Corrected accounting rerun — 2026-11-23

The repaired engine treats forecast D&A as an explicit operating expense, calculates EBIT after D&A, calculates cash taxes from EBIT, and adds D&A back once in FCFF. No approved assumptions or historical inputs were changed.

| Metric | Corrected base | Year 1 capex +10% corrected | Result |
|---|---:|---:|---|
| Year 1 capex | $2,305.4328m | $2,535.97608m | +$230.54328m |
| Year 1 EBIT | $1,047.6625m | $1,047.6625m | Unchanged |
| Year 1 cash taxes | $272.39225m | $272.39225m | Unchanged |
| Year 1 D&A | $1,741.1675m | $1,741.1675m | Added back once in FCFF |
| Year 1 FCFF | $189.11825m | -$41.42503m | Decreased $230.54328m |
| Enterprise value | $17,469.7716m | $17,346.4375m | Decreased $123.3341m |
| Equity value | -$1,048.0284m | -$1,171.3625m | Decreased $123.3341m |
| Per basic share | -$0.919323 | -$1.027511 | Decreased $0.108188 |
| Low/base/high | -$8.001293 / -$0.919323 / $12.778107 | -$8.001293 / -$1.027511 / $12.778107 | Liquidity checks remain explicitly visible and are not relaxed |

Corrected reruns: `outputs/forecast-base.json` and `outputs/changed-input-record/forecast-capex-y1-plus10-corrected.json`. The original locked files under `outputs/changed-input-record/forecast-base.json` and `forecast-capex-y1-plus10.json` remain historical evidence and were not overwritten.
