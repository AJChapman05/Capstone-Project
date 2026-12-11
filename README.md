**AI use:** OpenAI Codex assisted with design, implementation, source checks, testing, and draft documentation. Purdue GenAI Studio `gemma4:26b-a4b` reviewed the current financial snapshot; its guarded response and Codex’s source-based challenge are recorded in `docs/purdue-ai-review-record.json`. I conditionally confirmed Codex’s challenge and recommendation, subject to the evidence.

**Ownership and purpose:** The analysis and decision are mine, subject to my review. This is education, not investment advice.

# FIN 43900 historical integrated committee review

This teaching case joins a reused Starbucks corporate-finance model with a reused Project 2 portfolio mandate checker. It is a historical snapshot, not current market analysis. The corporate information cutoff is October 19, 2026, 4:00 p.m. Eastern; the investment signal date is October 2, 2026. The proposed 2% Starbucks allocation is hypothetical and funded by reducing the global equity index fund; it is not a trade. The cash-floor policy is a rule I selected for this capstone, not a Lab 13 requirement.

The current modeled cash-floor gate reports **FAIL** under the documented assumptions: base cash misses the selected $1,000m floor in FY2030, and low-case cash misses in FY2029 and FY2030. The direct issuer-limit check passes, but borrowing, turnover, and calendar-year loss compliance are not testable from the supplied portfolio evidence. Source readiness separately reports **NOT VERIFIED** because future restructuring timing and classification, production-cost depreciation calibration, and future facility availability cannot be established from the filings. The system decision remains **DEFER**. A modeled cash shortfall is not proof of actual Starbucks insolvency. See the [decision memo](docs/decision-memo.md), [financial reconciliation](docs/financial-evidence-reconciliation.md), and [source verification review](docs/source-verification-review.md).

## Run the application

Use Python 3.12 and a network connection to install the locked dependencies. Install Python 3.12 and ensure `python3.12` is on your PATH, or substitute the full path to that executable:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock
python integrated.py
python review_scenarios.py
python -m pytest -q -p no:cacheprovider tests
(cd corporate && PYTHONPATH=. python -m unittest discover -s tests -v)
(cd investment && python -m pytest -q -p no:cacheprovider tests)
python -m streamlit run app.py
```

Open the URL Streamlit prints. `visible_output.json` is the saved baseline for inspection; `integrated.py` regenerates it. `app.py` recalculates the integrated output and provides the guarded Purdue GenAI review workflow. See `docs/cold-run-status.md` for recorded clean-environment checks. Those recorded test counts predate the final $2.85bn capacity and prompt updates; rerun the commands above before treating the current revision as freshly tested. A reviewer on another machine has not repeated the run.

## Financial evidence and limits

The [financial reconciliation](docs/financial-evidence-reconciliation.md) separates filing facts from forecast assumptions. The FY2025 expense anchor excludes separately presented D&A and restructuring, while production-cost depreciation remains unquantified. Q3 restructuring charges and the later September estimate are modeled with explicit timing, tax, overlap, and asset-allocation assumptions. The baseline uses a conservative $2.85bn facility draw cap, deducting the full $150m letter-of-credit sublimit from the $3bn commitment; actual letter-of-credit usage and future facility access are not known. The filing-grounded facts and remaining unknowns are summarized in [source verification review](docs/source-verification-review.md). The scenario gate fails and source readiness remains NOT VERIFIED; neither status asserts actual future company performance.

## Investment component and Project 2 feedback

The reused investment component preserves the ALFRED BAA vintage, labels BAA as a yield rather than a credit spread, and treats the 60/40 portfolio as a comparison benchmark. The portfolio checker aggregates exposures for each non-exempt issuer. The [Project 2 feedback repair record](evidence/project2-feedback-repairs.md) documents the relevant corrections, including the 10% calendar-year loss limit (not 15%), a proposed measurement method that still needs mandate approval, and illustrative reserve and transaction-cost sensitivities. Actual borrowing, turnover, five-day liquidity for Starbucks, sourced trading costs, and loss-limit compliance remain untestable or incomplete. Candidate A is held fixed; the sensitivities do not claim actual costs or reoptimization. Details and provenance are in [Project 2 feedback repairs](evidence/project2-feedback-repairs.md).

The project retains the historical share-price discrepancy ($97.87 versus $98.26) and makes no price-dependent recommendation. The changed-input record and its authorship clarification are documented in [the locked changed-input record](docs/locked-changed-input-record.md); the record’s original dates and saved results remain historical evidence.

## Purdue GenAI review

The load-bearing review functions are `ai_review.py:call_genai`, `ai_review.py:guard`, and `ai_review.py:committee_review`, used by `app.py`. If the API route is unavailable, the assignment allows the manual prompt-and-paste route. The current prompt is [PURDUE-GENAI-PROMPT.txt](PURDUE-GENAI-PROMPT.txt). The current response passed the structural guard; I conditionally confirmed Codex’s source-based challenge and recommendation, subject to the evidence. The guard checks structure and claim statuses, not whether the AI’s prose is true. Human review cannot override a failed cash gate, unresolved source readiness, or mandate blockers. The committee review is documented, while the system remains deferred for decision use.

## Submission status

Drafts for all three required videos are in `docs/video-1-script.md`, `docs/video-2-script.md`, and `docs/video-3-script.md`. I still need to review and record them. Video 1 is limited to 6 minutes, Video 2 to 10 minutes, and Video 3 to 8 minutes and must open with the live app. YouTube links, accurate captions or transcripts, titles, durations, timestamps, and access checks remain to be added to the manifest.

The current assignment and checklist are preserved in `docs/capstone-assignment.md` and `docs/major-project-student-checklist.md`. I follow their direction not to submit Editions A or B and to skip the research-evolution item. Repository publication, final manifest completion, Brightspace attachments, and access checks remain outstanding; see `docs/submission-status.md` and `docs/requirements-tracker.md`. The separate analytic rubric was not included in the folder, so I could not check this README against its additional scoring criteria. Publishing the launch post is optional.
