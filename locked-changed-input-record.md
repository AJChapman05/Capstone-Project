# Locked Changed-Input Record — pre-run

Status: **Prediction received; not committed or pushed; changed case not run.** The user previously disclosed that the same prediction was prepared with Codex under the professor's verbal permission. The subsequent message repeats the prediction without an authorship disclosure. This record does not assert that the prediction was AI-off. The capstone assignment requires an AI-off prediction; the applicability of the disclosed verbal permission remains unresolved. Do not run the changed case until the applicable requirement is resolved and the pre-run prediction is committed, successfully pushed, and accessible on the intended GitHub repository.

## Prediction supplied by the student — verbatim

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

**Earlier authorship disclosure supplied with the same prediction:**

> AI-assisted pre-run prediction prepared with Codex under the professor's
> verbal permission for AI use on this part of the assignment.

## Baseline and change — complete before the run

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
- Justification and source or student-assumption designation: floor is a student judgment; see `evidence/starbucks-assumptions.md`, A-021. This is a proposed sensitivity, not a company policy.
- Planned changed-case output location, separate from baseline: `evidence/locked-changed-input/changed/` after the required pre-run publication and authorization conditions.
- Treatment of the reviewed-input hash guard and provenance review: the approved baseline guard must remain intact. A controlled changed-case method and provenance review must be documented before execution; a hash mismatch must not be silently presented as reviewed evidence.
- Baseline tests: `evidence/locked-changed-input/baseline/tests.txt`: capstone 6 passed, corporate 18 passed, investment 10 passed; captured 2026-12-07 with timestamps in that file, using Python 3.9.6 and the existing Project 2 environment. No clean Python 3.10+ run is claimed.

## Prediction provenance — before the run

- Prediction, expected directions, financial decision effect, threshold and reasoning: supplied verbatim above.
- Expected system-for-decision-use effect: not specified in the supplied prediction.
- Date and time authored: not supplied; no inferred authorship timestamp.
- AI-off requirement or documented applicable instructor clarification: unresolved; see disclosure above.

## Immutable pre-run publication

- GitHub repository URL:
- Commit identifier and direct URL to the committed prediction:
- Successful push date and time (with time zone), and verification evidence:
- Baseline commit or snapshot identifier and verification:
- Changed-case run date and time (with time zone):
- Confirmation the GitHub commit and successful push preceded the run:

## Results — complete only after the authorized run

- Actual input value and units:
- Actual material outputs and units, with baseline comparison:
- Actual direction versus predicted direction:
- Actual financial decision and effect:
- Actual system-for-decision-use recommendation and effect:
- Numeric decision threshold result and comparison:
- Evidence links, output files, execution command and test results:
- Failure diagnosis if actual and predicted directions or decision effects differ:
- Limitations, corrections, and disposition:
- Baseline configuration and output confirmed unchanged, with hashes:
