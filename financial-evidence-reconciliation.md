# Financial evidence and forecast reconciliation

Revised 2026-12-10. This educational model uses the corporate information available by October 19, 2026. Amounts are USD millions unless stated otherwise. Source-reported amounts, model assumptions and unresolved facts are distinguished below. The modeled cash-floor result is conditional; it is not a verified forecast of Starbucks' actual cash.

## Operating expenses and depreciation

Starbucks' [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/829224/000082922425000114/sbux-20250928.htm) reports revenue of 37,184.4, total operating expenses of 34,495.6, product and distribution costs of 11,658.2, separately presented D&A of 1,684.7, and restructuring and impairments of 892.0. The copied historical model's non-product operating-expense aggregate is 34,495.6 − 11,658.2 = 22,837.4 and includes those D&A and restructuring lines.

For the **new illustrative forecast**, the starting ongoing expense ratio removes both separately reported historical lines: (22,837.4 − 1,684.7 − 892.0) / 37,184.4 = **54.4871%**. This avoids automatically carrying that FY2025 restructuring line into the FY2026 one-time scenario and deducting the separately reported D&A line through both the anchor and the forecast proxy. The base ratio decreases 0.5 percentage point annually; low is one point above base and high is 0.5–1.5 points below. These future paths are analytical assumptions, not company guidance.

The 10-K says some production/distribution depreciation is included in product and distribution costs. Its precise historical and future allocation is not established in this model; treating the projected cost ratio as exclusive of the separately modeled depreciation proxy is an assumption, so residual overlap risk remains. The 1,771.5 cash-flow D&A addback and 1,684.7 earnings-statement D&A line are distinct and are not interchangeable. This model does not claim to have reconstructed the full depreciation and product-cost bridge.

## Restructuring: Q3 reported amounts plus later pre-cutoff estimate

The [FY2026 Q3 10-Q, restructuring note](https://www.sec.gov/Archives/edgar/data/829224/000082922426000130/sbux-20260628.htm) reports charges through June 28 of **115.9** for FY2025 restructuring plans and **299.9** for FY2026 plans: **415.8 total**. Across both plan vintages, the combined breakdown is 260.8 of disposal/impairment (43.4 FY2025-plan plus 217.4 FY2026-plan), 100.4 of employee severance and related costs (20.5 plus 79.9), and 54.6 of lease exit costs and ROU amortization (52.0 plus 2.6). The FY2026-plan-only amounts are 217.4, 79.9, and 2.6, totaling 299.9; the FY2025-plan amounts total 115.9. The 260.8 and 100.4 values used below are correctly combined across both plan vintages, not FY2026-plan-only figures. The last is a mixed category, not a filing statement that all 54.6 is cash. The 10-Q also reports prior-plan accruals and payments and anticipates approximately 230 of further costs across the remainder of FY2026 and first half of FY2027; their cash/noncash split and overlap with forecast assumptions are not fully reconciled.

The later pre-cutoff [September 2026 8-K](https://www.sec.gov/Archives/edgar/data/829224/000082922426000145/sbux-20260922.htm) estimates **300** for additional closures, including approximately **200 cash** and **100 noncash**. It anticipates a significant portion in FY2026 but does not supply a complete payment and tax schedule.

The revised **FY2026 model scenario** makes these explicit, uncertain choices:

| Source amount | Scenario treatment | Qualification |
|---|---|---|
| Q3 combined 260.8 disposal/impairment across FY2025 and FY2026 plans | Noncash impairment, FY2026 | Allocated entirely to PP&E in the model; actual asset categories may differ. |
| Q3 combined 100.4 employee/severance costs across FY2025 and FY2026 plans | Cash charge, FY2026 | Assumed paid in the same year; reported expense does not prove payment timing. |
| Q3 combined 54.6 lease exit costs/ROU amortization across FY2025 and FY2026 plans | Cash charge, FY2026 | Conservative simplifying assumption: the filing's mixed category includes noncash ROU amortization, so this is not a reported cash figure. |
| September estimate 200 cash + 100 noncash | Cash charge 200 and noncash impairment 100, FY2026 | Assumes full recognition/payment in FY2026, no overlap with Q3 amounts, and all impairment allocated to PP&E. Actual timing, overlap, allocation and final amounts are not established. |

The scenario therefore models **355 cash-charge expense and 360.8 noncash impairment** in FY2026. Both reduce income; the noncash impairment is added back once in operating cash flow and FCFF and reduces modeled PP&E. It is not counted as a 360.8 cash payment. Both charges receive the model's assumed immediate 26% tax effect. Cash taxes and deductibility may differ. The separate expected 230 of additional prior-plan costs, prior-plan accrual settlements and the actual interim-to-annual bridge are not separately modeled; the copied other-liability aggregate remains simplified. These gaps and possible overlap with operating costs remain material limitations—not evidence that the full restructuring cash schedule is verified. `review_scenarios.py` tests the additional estimated 230 as incremental pretax cash expense in FY2027 under the model tax convention. Treating all of that mixed estimate as cash in one year, and assuming no overlap, is a stress assumption—not a reported payment schedule. In this stress, modeled FY2030 base cash falls from 213.24 to 23.44 and low cash falls from -2,977.77 to -3,160.80; the same years fail the selected floor.

## Financing

The [FY2026 Q3 10-Q](https://www.sec.gov/Archives/edgar/data/829224/000082922426000130/sbux-20260628.htm) reports a **3,000** unsecured revolver at June 28, 2026, of which up to **150** may be used for letters of credit, with no revolver or commercial-paper borrowing outstanding then; the facility matures June 13, 2030. Commercial paper is backstopped by the same facility and is not added again. The model uses a $2,850 baseline draw cap, conservatively deducting the entire $150 letter-of-credit sublimit from the $3,000 contractual commitment because actual LC usage was not disclosed. This is a lower-bound scenario, not verified net capacity; a $3,000 gross-commitment case remains an upper-bound sensitivity. The $1,000 cash floor, 5% annual interest and fixed dividends are modeling assumptions. Capacity at October 19 and through the forecast is not established.

The revised annual scenario permits no new year-end draw after FY2029 and assumes all modeled facility draws are repaid during FY2030 without refinancing. Because this is annual rather than intrayear modeling, the code charges a full year's interest on opening draw balances even in the repayment year; actual timing and rates differ. It does not model refinancing or assume a discretionary dividend or capex cut. This is a conservative scenario, not a claim about actual access, repayment, covenants, or company policy. A $3,000m gross-commitment upper-bound, lower caps and a dividend sensitivity are in `review_scenarios.py`. It also tests all 54.6 of the mixed Q3 lease category as noncash and a one-year delay of the September closure estimate. These are contrasting assumptions, not observed classifications or payment dates. The all-noncash alternative still allocates the impairment proxy to PP&E rather than a full ROU-asset roll-forward, so it is a sensitivity rather than a precise lease-accounting model.

## Revised model output

| Fiscal year | Base cash ($m) | Base meets $1bn? | Low cash ($m) | Low meets $1bn? |
|---|---:|---|---:|---|
| 2026 | 1,695.75 | Yes | 1,182.86 | Yes |
| 2027 | 1,000.00 | Yes | 1,000.00 | Yes |
| 2028 | 1,000.00 | Yes | 1,000.00 | Yes |
| 2029 | 1,000.00 | Yes | 498.02 | No |
| 2030 | 213.24 | No | -2,977.77 | No |

The scenario cash-floor gate **FAILS**: the base misses in FY2030 and the low case misses in FY2029 and FY2030. The policy requires both cases to meet the assumed floor every year. Source readiness remains **NOT VERIFIED**: the Q3 restructuring categories and prior-plan cash settlements, payment/tax/asset assumptions, production-cost depreciation, and actual future facility access/refinancing are not fully reconciled. The modeled negative cash is a warning under the assumed financing policy, not a claim of actual Starbucks insolvency. The proposed allocation remains BLOCK / DEFER, and system use remains DEFER.

The former engine, assumptions, output, sensitivity results and hash manifest are preserved in `evidence/pre-financial-evidence-revision/`. The revised manifest hashes the revised files for identity; matching hashes do not certify forecast assumptions. The historical locked changed-input record is not rewritten. The response for the current $2,850m baseline passed the guard; Codex’s source-based challenge and recommendation were conditionally confirmed by me. The committee review is recorded as complete for committee consideration, while the system remains deferred for unresolved source and mandate evidence.
