# Locked Changed-Input Record — pre-run

Status: Completed; the original prediction and run evidence are preserved below. The AI-off authorship clarification was recorded after the run without changing the prediction text or its pre-run commit.

## My pre-run prediction — verbatim

Selected input: Minimum year-end cash floor

Old value and units: $1,000 million
New value and units: $1,500 million

Prediction:
Increasing the minimum year-end cash floor by $500 million will cause
forecast financing draws to increase or remain unchanged. Forecast year-end
cash will increase or remain unchanged, subject to the model's financing
mechanics and interest expense.

The higher floor will make the base- and low-case liquidity checks at least
as difficult to pass. I predict that the corporate liquidity gate will not
improve as a result of this change.

Numeric decision threshold:
The threshold is $1,500 million of year-end cash in every forecast year in
both the base and low scenarios. A forecast year below that floor is a
liquidity-check failure under the proposed gate. Missing, invalid, or
unreconciled evidence leaves the gate not testable.

Expected decision effect:
I predict that the proposed Starbucks allocation will remain blocked or
deferred, rather than becoming eligible for further review. Other unresolved
mandatory mandate checks may independently prevent the allocation.

Reasoning:
A higher cash floor increases the amount of cash the company must maintain.
It may require additional financing, which can also increase interest expense.
The actual result depends on how the existing forecast handles financing and
the revised floor.

## Baseline and changed input

- Decision and intended user: hypothetical long-only portfolio committee reviews a proposed 2% Starbucks allocation; no trade.
- Baseline configuration file and SHA-256: `corporate/data/assumptions/approved.json`; `1bbeb5031a0a02c0ccfbf432a3fb21236ccf734cf7d1d4fe9b9f8de626478b38`. Snapshot: `evidence/locked-changed-input/baseline/assumptions.json`.
- Baseline visible output file and SHA-256: `visible_output.json`; `72a2d4eded0c5761a1b5a3e1cef4a0775393b822940917e0c51128b27e6a129a`. Snapshot: `evidence/locked-changed-input/baseline/visible_output.json`.
- Baseline material output and financial action: corporate gate FAIL; hypothetical allocation BLOCK / DEFER. Base and low scenarios have failures in FY2027–FY2030.
- Baseline system-for-decision-use recommendation: DEFER pending AI evidence, source review, unresolved mandate items, and cold run.
- Source cutoff and signal date: corporate 2026-10-19 16:00 Eastern; investment signal 2026-10-02.
- Exactly one input and location, including index or scenario where relevant: `financing_policy.minimum_cash`, applied to both base and low scenarios.
- Existing value and units: 1,000 USD million.
- Proposed value and units: 1,500 USD million.
- Inputs held fixed and applicable scenario overrides: all other baseline assumptions and existing base/low overrides remain fixed.
- Justification and source or my-assumption designation: the floor is my judgment; see `evidence/starbucks-assumptions.md`, A-021. This is a proposed sensitivity, not a company policy.
- Changed-case outputs: `evidence/locked-changed-input/changed/assumptions.json` and `comparison.json`; the baseline snapshots remain separate and unchanged.
- Treatment of the reviewed-input hash guard and provenance review: the approved baseline guard must remain intact. A controlled changed-case method and provenance review must be documented before execution; a hash mismatch must not be silently presented as reviewed evidence.
- Baseline tests: `evidence/locked-changed-input/baseline/tests.txt`: capstone 6 passed, corporate 18 passed, investment 10 passed; captured 2026-12-07 with timestamps in that file, using Python 3.9.6 and the existing Project 2 environment. No clean Python 3.10+ run is claimed.

## Prediction provenance — before the run

- Prediction, expected directions, financial decision effect, threshold and reasoning: supplied verbatim above.
- Expected system-for-decision-use effect: not specified in the supplied prediction.
- Date and time authored: not supplied; no inferred authorship timestamp.
- AI-off authorship: On 2026-12-10, I clarified that I wrote the original prediction without AI before the run. The prediction wording and original commit are unchanged; the clarification was recorded afterward.

## Pre-run publication and execution evidence

The pre-run prediction is preserved at [commit `572f8b9291d8210bca72e068377734288f9297c2`](https://github.com/AJChapman05/Capstone-Project/commit/572f8b9291d8210bca72e068377734288f9297c2) and [the committed record](https://github.com/AJChapman05/Capstone-Project/blob/572f8b9291d8210bca72e068377734288f9297c2/locked-changed-input-record.md). GitHub API and raw-file access were checked before execution. The commit timestamp was 2026-12-07 22:25:52 UTC; the exact push time is unavailable. The changed run began at 2026-12-07 22:44:25 UTC, so the accessible commit predates execution. Baseline snapshot identifiers and restoration hashes, changed-case results, decision effect, prediction comparison, diagnosis, and test log are given in the executed record below.

## Executed record — December 7, 2026

- **Pre-run GitHub evidence:** [commit 572f8b9291d8210bca72e068377734288f9297c2](https://github.com/AJChapman05/Capstone-Project/commit/572f8b9291d8210bca72e068377734288f9297c2) contains the prediction at [the repository root](https://github.com/AJChapman05/Capstone-Project/blob/572f8b9291d8210bca72e068377734288f9297c2/locked-changed-input-record.md), not under `docs/`. GitHub's API and raw file were accessible and checked before execution. Commit timestamp was 2026-12-07 22:25:52 UTC; the exact push time is not independently available. The accessible commit preceded execution.
- **Changed run:** 2026-12-07 22:44:25 UTC, start and end at second precision. Changed only `financing_policy.minimum_cash` from 1,000 to 1,500 USD million in a separate copy, checked by comparing all other values to the baseline. Script: `PYTHONDONTWRITEBYTECODE=1 python3 evidence/locked-changed-input/changed/run_case.py`. Changed configuration and outputs: `evidence/locked-changed-input/changed/assumptions.json` and `comparison.json`.
- **Baseline evidence:** `evidence/locked-changed-input/baseline/` contains the assumptions, visible output, and test log. The canonical baseline provenance guard passed before the scenario. The controlled changed case uses the unchanged reviewed source and model plus an explicitly labeled sensitivity I selected; it does not silently update the canonical reviewed hashes or assert the changed floor is company policy.
- **Results:** In USD millions, base FY2026 cash rose 1,000.00 to 1,500.00; FY2027 cash fell 627.08 to 608.58; FY2028–FY2030 cash each fell 18.50. Low FY2026 cash rose 1,000.00 to 1,500.00; FY2027 cash fell -386.73 to -405.23; FY2028–FY2030 cash each fell 18.50. In both scenarios FY2026 draws rose 500.00 while FY2027 draws fell 500.00. Cumulative draws reached the same 3,000.00 maximum by FY2027. Full annual values appear in `comparison.json`.
- **Threshold and decision:** At the changed 1,500 USD million floor, both scenarios pass FY2026 and fail FY2027–FY2030. The corporate gate remains FAIL and the hypothetical investment allocation remains BLOCK / DEFER, consistent with the predicted gate and financial decision. Portfolio weights and mandate checks do not change. The system-use recommendation remains DEFER because the outstanding AI, evidence, mandate and cold-run limitations are unchanged.
- **Prediction comparison and diagnosis:** FY2026 cash and draw increased, but later cash decreased and the FY2027 draw decreased; these outcomes differ from a prediction of nondecreasing cash and annual draws in every year. The higher floor moves 500 USD million of drawing from FY2027 to FY2026, and the same 3,000 million cap is exhausted. Extra FY2027 financing interest of 25 million reduces after-tax cash by 18.50 million under the model's 26% tax convention; the cash difference persists. This is a model-mechanics explanation, not a company forecast.
- **Tests:** `evidence/locked-changed-input/changed/tests.txt`: capstone 6 passed, corporate 18 passed, investment 10 passed, all exit code zero, on 2026-12-07 17:44:37–17:44:38 EST. These use Python 3.9.6 and existing environments; they do not establish a clean Python 3.10+ cold run.
- **Baseline restoration check:** The canonical files were never overwritten. At 2026-12-07 17:44:44 EST, canonical assumptions and baseline snapshot both had SHA-256 `1bbeb5031a0a02c0ccfbf432a3fb21236ccf734cf7d1d4fe9b9f8de626478b38`; canonical visible output and snapshot both had SHA-256 `72a2d4eded0c5761a1b5a3e1cef4a0775393b822940917e0c51128b27e6a129a`. No restoration mutation was necessary.
- **Authorship clarification:** On 2026-12-10, I confirmed that I wrote the original prediction without AI before the run. The earlier record contained conflicting disclosure; this later statement documents my clarification without changing the committed prediction or its timestamp. Changed results and the updated record remain local until publication.
