# Source, assumption, and recommendation review

**Historical forecast:** This review and its numerical sensitivity table describe the pre-financial-evidence-revision model. The revised forecast and current figures are in `docs/financial-evidence-reconciliation.md`; the underlying source cautions remain relevant.

Review date: 2026-12-10. Corporate information cutoff: October 19, 2026 at 4:00 p.m. Eastern. Investment signal date: October 2, 2026. This review tests whether the stated recommendation follows from the inputs; it does not assert that every forecast input has been independently verified or approved.

## Recommendation and cross-component evidence

This historical review described a prior forecast snapshot. Under the current revised forecast, the base case misses the assumed $1,000 million cash floor in FY2030 and the low case misses it in FY2029–FY2030. The current output and source-readiness status are documented in `docs/financial-evidence-reconciliation.md` and `visible_output.json`; do not use the following historical sensitivity figures as current results. Borrowing, actual turnover and calendar-year loss compliance remain untestable. The supported draft action is therefore to **block/defer the hypothetical allocation** and **defer the system for decision use** pending source reconciliation and mandatory mandate evidence. The $1,000 million floor and the requirement that both cases pass are scenario-policy choices, not Starbucks-reported requirements. An issuer pass is not a corporate credit assessment, and a forecast failure is not proof of actual insolvency.

## Material pre-cutoff restructuring source

Starbucks' [September 2026 Form 8-K](https://www.sec.gov/Archives/edgar/data/829224/000082922426000145/sbux-20260922.htm) identifies approximately 250 North American store closures, about $300 million in anticipated restructuring charges, of which approximately $200 million is expected to be cash and $100 million noncash. Starbucks expected most closures and a significant portion of those charges in fiscal 2026; it did not specify a complete cash-payment schedule. Its [September 24 announcement](https://about.starbucks.com/press/2026/creating-coffeehouses-customers-love-and-partners-are-proud-of/) corroborates the closure plan. Both predate the cutoff. The filing also changed FY2026 global net-opening guidance from 600–650 to about 440.

The current forecast uses a FY2025 historical base, direct revenue growth assumptions, a generic operating-expense path and no explicit restructuring charge or store-count bridge. It has **not been demonstrated** whether the existing expense assumptions already capture any of this plan. Its effect on forecast revenue, cash, impairment and financing capacity is therefore unresolved and material to the corporate gate. Do not simply subtract the entire $200 million from a single forecast year: timing, tax, prior accruals, any inclusion in the existing expense assumptions and double counting must be reconciled first. The noncash impairment must not be treated as a cash outflow. Before relying on the model, map the expected charge and cash timing into the forecast, identify any overlap, and rerun base/low outcomes and the integrated gate. No numerical effect on the recommendation is claimed until that is done.

## Other material assumptions and evidence

| Input | Review | Decision consequence / what would change the assessment |
|---|---|---|
| FY2025 starting point | The FY2025 10-K and FY2026 Q3 10-Q in the source ledger precede the cutoff; the model uses the annual historical base and selected Q3 financing/bridge data. | The Q3 balances are not a full FY2026 year-end update, and later disclosures must not be treated as known at the cutoff. Reconcile period and entity definitions before replacing inputs. |
| Cash floor, revolving facility and interest | The $1,000m cash floor, $2,850m baseline draw cap and 5% incremental interest rate are explicit scenario assumptions. The facility headline size is not proof that the full amount is unused and available: commercial paper, existing draws, covenants, maturity and timing need reconciliation. | A tighter or less available facility could worsen the modeled gate; changes to dividend, capex, or refinancing assumptions could change it in either direction. No assumption should be presented as company policy. |
| Dividends and cash management | Annual dividends stay at $2,771.4m and the model does not automatically cut dividends or capex, refinance, or raise equity. | These mechanical choices contribute to later negative forecast cash; real management could respond differently. Negative modeled cash signals an incomplete funding plan under these assumptions, not actual failure. |
| Growth, margin and D&A | Base and low revenue growth, margins, expenses, capex and depreciation are judgments (`evidence/starbucks-assumptions.md`). D&A proxy based on cash-flow D&A divided by net PP&E is not an asset-life schedule. | Store closures and costs may affect these paths; test assumptions against dated filings and avoid mixing cash-flow D&A with separately reported income-statement D&A. |
| 2026-10-19 share price | Starbucks' own [historical quote page](https://investor.starbucks.com/stock-info-and-resources/stock-quote-and-stock-chart/default.aspx?LanguageId=1) and [Yahoo historical data](https://finance.yahoo.com/quote/SBUX/history/?p=SBUX) show $97.87 in the accessible historical results. | These later retrieved sources support $97.87 as a historical observation but do not explain the prior Financial Times $98.26 figure or prove the exact quote available at the cutoff. No price-dependent upside or valuation recommendation is made until the competing observation and adjustment conventions are reconciled. |
| Investment signal and loss limit | The preserved ALFRED vintage matches the input observations; BAA yield is not an isolated credit spread. Lab 13's calendar-year loss limit is 10%; the measurement and breach process are proposed. | The signal is a selection heuristic, not a return forecast. Loss compliance needs actual time-weighted returns, costs and approved methodology; the estimate of volatility does not prove compliance. |

## Reversal and review conditions

Reassess the proposed allocation only after the restructuring evidence and forecast treatment are reconciled, both corporate scenarios pass the selected or revised cash-floor policy, and each mandatory portfolio condition is supported; a pass means further human review, not an automatic trade. If validated inputs or policies change, regenerate all outputs and re-examine both conclusions. A failed source reconciliation, deteriorating cash forecast, untestable mandate or unsupported AI claim strengthens the case to defer. The system itself remains deferred until the committee accepts the remaining limitations. The response passed the guard, and I accepted Codex’s challenge; assumptions still require reconciliation and the decision must follow the evidence.

## Reproducible sensitivities — 2026-12-10

Run `python review_scenarios.py`; results are in `evidence/assumption-sensitivity.json`. These are isolated assumption scenarios: the approved inputs and original changed-input record are not overwritten. The numerical gate below assumes the given inputs and is not evidence that actual restructuring payments or facility availability have been reconciled.

| Scenario | Base failures | Low failures | Interpretation |
|---|---|---|---|
| Baseline, $2,850m draw cap and unchanged dividends | 2027–2030 | 2027–2030 | Conditional model output, not verified cash forecasts. |
| $1,500m cap | 2027–2030 | 2027–2030 | In 2027 base cash falls from $627.08m to -$872.92m. |
| No incremental capacity | 2026–2030 | 2026–2030 | Illustrates reliance on availability; not a claim that the facility is unavailable. |
| Dividends reduced by 50% for all five years | None | 2028–2030 | The base passes but low still fails; not an asserted company policy or a recommendation to cut dividends. |
| Incremental $200m after-tax cash proxy in FY2026 or FY2027 | 2027–2030 in each timing | 2027–2030 in each timing | The same floor-failure years remain. The proxy assumes no overlap and an immediate 26% tax benefit, encoded as a one-time non-operating expense; it is not the filing’s payment schedule or a fully reconciled restructuring model. |

The June Q3 source documents a $3bn revolver with no borrowings and a backstopped commercial-paper program, but this does not prove unused capacity at the later cutoff or over five years; covenants and debt maturities also matter. The fixed 5% rate and flat dividends are scenario judgments. These tests quantify consequences but do not establish actual facility headroom, a cash-payment date or tax treatment. Consequently source readiness remains NOT VERIFIED until the evidence is reconciled.

A later historical audit identified a material mismatch between the historical D&A-inclusive expense ratio and the model’s excluding-D&A forecast convention. The audit, alternative scenario results, and unresolved product-cost D&A are in `docs/starbucks-historical-audit.md`.
