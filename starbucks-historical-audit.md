# Starbucks historical evidence audit

**Forecast revision:** The audit below describes the prior 61% expense baseline and the issues it exposed. The current forecast removes separately reported FY2025 D&A and restructuring from the ongoing-expense anchor and explicitly models FY2026 charges. See `docs/financial-evidence-reconciliation.md` for current results and remaining limitations.

Audit date: 2026-12-10. Amounts below are USD millions except percentages and share counts. Corporate decision cutoff: 2026-10-19 4:00 p.m. Eastern. The purpose is to trace the figures used by the current capstone, not to assert that every assumption is verified. Sources retrieved later are used to check historical filings; that retrieval date is not the date the information was originally available.

## FY2025 audited base: filed figures and transformations

The [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/829224/000082922425000114/sbux-20250928.htm), statements of earnings, balance sheets and cash flows, is the primary source for the stored `corporate/data/historical/verified.json` base year ending September 28, 2025. The following entries match the filing:

| Entry | Filing / stored value | How the model uses it |
|---|---:|---|
| Net revenue | 37,184.4 | Historical revenue, not a 2026 forecast. |
| Product and distribution costs | 11,658.2 | Labeled `cost_of_sales` for the model; this filing category is not a complete retail cost-of-revenue measure. |
| Interest expense; tax expense; net earnings including noncontrolling interests | 542.6; 650.6; 1,856.7 | Net income includes noncontrolling interests; expense signs are positive model inputs. Earnings attributable to Starbucks alone were 1,856.4. |
| Cash; short-term investments; receivables; inventories; prepaid/other current assets | 3,219.8; 247.2; 1,277.5; 2,185.6; 452.2 | Direct balance-sheet values; short-term investments remain separate from cash. |
| Net PP&E; accounts payable; accrued liabilities | 8,493.5; 1,852.8; 2,359.7 | Direct balance-sheet values. |
| Total assets; liabilities; total deficit including noncontrolling interests | 32,019.7; 40,108.9; -8,089.2 | Balance-sheet identity holds. The deficit is not the shareholders-only deficit (-8,096.6). |
| Income-statement D&A; cash-flow D&A | 1,684.7; 1,771.5 | Distinct filing lines; the latter is a cash-flow add-back and is not the same number as the separately reported expense line. |

The stored 22,837.4 `operating_expenses` is **not a separately reported line**: it equals filing total operating expenses of 34,495.6 less product and distribution costs of 11,658.2. It includes the 1,684.7 separately reported D&A expense. The stored 361.1 `non_operating_income_expense` is a **model bridge**: 247.8 income from equity investees plus 113.3 interest income and other, net. Starbucks includes equity-investee income in its reported operating income; the model moves it to a separate bridge. These conventions reproduce earnings but do not make the resulting subtotal identical to the filing's operating income.

FY2025 other noncurrent assets of 16,143.9 and other liabilities of 19,821.6 are aggregates, not individual filing lines; total debt of 16,074.8 is 1,498.9 current plus 14,575.9 long-term. The JSON's `source_ledger` field still points to the source project's `docs/source-ledger.md`; the copied source ledger in this capstone is `evidence/starbucks-source-ledger.md`. The historical JSON is preserved unchanged as a hashed snapshot, so this path mapping is explicitly recorded here rather than silently changing the reviewed file.

## Material forecast calibration issue

The first-year forecast uses operating expenses of **61.0% of revenue**, described in the original assumption record as close to the FY2025 reported operating-expense ratio, and the engine treats this forecast ratio as **excluding D&A**, which it subtracts separately. But the historical 22,837.4 aggregate used for the comparison includes 1,684.7 D&A: its ratio is 61.42%, whereas subtracting that separately reported D&A gives 21,152.7 or **56.89%** of revenue. The 61.0% assumption could be a deliberate higher forecast excluding D&A, but the existing “near FY2025” rationale does not support that interpretation without an additional expense bridge. It may overstate expenses if the historical ratio was carried forward with D&A embedded. The filing also says some production/distribution depreciation is included in product and distribution costs, so simply subtracting the separately reported D&A line is not proof that all forecast depreciation is cleanly separated. Resolve both definitions before claiming the forecast is corrected.

`python review_scenarios.py` includes an **illustrative** alternative that subtracts the FY2025 separately reported D&A-to-revenue ratio (approximately 4.53 percentage points) from each forecast opex percentage in both the base and low cases, with other inputs held fixed. Under that hypothetical convention, base floor failures move from FY2027–FY2030 to FY2030 only; low-case failures move from FY2027–FY2030 to FY2028–FY2030. This demonstrates material sensitivity, not an approved correction or an estimate of actual results. It does not establish future costs, account for all D&A embedded in product costs, or reconcile the later restructuring plan. The baseline scenario gate now reports FAIL; source readiness remains NOT VERIFIED. The baseline assumptions and preserved changed-input history remain unchanged.

## FY2026 interim evidence and decision-date limits

The [FY2026 Q3 Form 10-Q](https://www.sec.gov/Archives/edgar/data/829224/000082922426000130/sbux-20260628.htm) was available by the decision cutoff. Its June 28 balance sheet reports cash **3,449.8**, short-term investments **160.5**, and net PP&E **6,991.8**; the cover reports **1,140.0 million** basic shares outstanding at July 23, 2026. The cash and investments are used in the valuation bridge, while the forecast still begins with the FY2025 balance sheet (including cash 3,219.8 and PP&E 8,493.5). These are different dates and purposes, not a single reconciled FY2026 opening balance. The Q3 facility disclosure reports $3bn available at the Q3 date with no revolver or commercial-paper borrowing then outstanding, subject to covenants and maturities; it does not establish the later cutoff or multi-year availability.

The [September 2026 Form 8-K](https://www.sec.gov/Archives/edgar/data/829224/000082922426000145/sbux-20260922.htm) predates the cutoff and estimates roughly $300m restructuring charges, including $200m cash and $100m noncash. The allocation of those charges, cash timing, tax effects and overlap with the expense assumptions remain unverified. A two-date, incremental after-tax cash proxy is shown in the sensitivities; it is not a reconciled restructuring schedule. The fiscal 2026 full-year release occurred after the cutoff and must not be used as though available then.

## Status and next decision

The financial-statement entries checked above are traceable, but passing arithmetic tests does not validate a forecast or remove the material expense/D&A, restructuring, facility, tax and scenario uncertainties. Reconcile expense definitions and forward-looking assumptions, review the 2026 interim-to-annual transition and restructuring timing, then rerun both model and integrated tests. Maintain the separate `NOT VERIFIED` source-readiness block and the block/defer recommendation until the relevant evidence is reconciled. Prior financial records under `evidence/` are historical artifacts and retain their original numbers; refer to this audit and `docs/validation-and-ai-use.md` for current interpretation.
