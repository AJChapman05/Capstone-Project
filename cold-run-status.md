# Clean-environment verification — 2026-12-10

A fresh project copy was made in `/private/tmp/capstone-final-review` without the original virtual environment. CPython 3.12.16 was downloaded into a temporary location, a new isolated virtual environment was created, and the dependencies in `requirements.txt` were installed from the package registry. The resolved versions were captured in `requirements.lock`; `uv pip sync --offline` checked that the lock matches the environment. Streamlit 1.68.0 and pytest 9.2.0 were used.

Commands, from the copied project root (the environment was created using uv rather than the README's `python3 -m venv`):

```sh
python integrated.py
python -m pytest -q -p no:cacheprovider tests
(cd corporate && PYTHONPATH=. python -m unittest discover -s tests -v)
(cd investment && python -m pytest -q -p no:cacheprovider tests)
python -m streamlit run app.py --server.headless true --server.port 18543 --server.address 127.0.0.1 --browser.gatherUsageStats false
```

Results: output generation succeeded with BLOCK / DEFER; capstone tests 6 passed, corporate tests 18 passed, and investment tests 11 passed. The app started on `127.0.0.1:18543`; startup initially failed because the sandbox disallowed binding a port, and succeeded after permitted local-port access. The app test exercised the visible interface; server startup is not evidence of an independent reviewer or remote access. The 3.12-generated output differed from the existing 3.9 output only at floating-point precision in one cash value (about 1e-12 USD million); the decision and displayed figures were unchanged. The preserved changed-input baseline was not overwritten.

This is a clean environment on the same machine, not a cold review by another person or machine. It does not validate the AI review or source judgments. Earlier 2026-12-07 attempts did not find Python 3.10+ and did not run the full clean check.

## Follow-up checks after the reconciliation change

The revised copy was tested on this machine using the existing isolated Python 3.12 environment: 7 integration/app/sensitivity tests, 18 corporate tests and 12 investment tests passed. The Streamlit test covers the revised interface. This is a follow-up test run, not a new independent-person or different-machine cold check.

## README audit — 2026-12-10

A fresh copy used Python 3.12.16, the Python 3.12 executable with `-m venv`, and `python -m pip install -r requirements.lock`, matching the README workflow. Running `integrated.py`, `review_scenarios.py`, and the three documented test commands produced 7 capstone, 18 corporate and 12 investment passes. Streamlit started with local-only address and port options in the fresh environment. The sandbox initially blocked network/package access and local port binding; both succeeded after approved access. This verification used the same machine and is not an independent-person or different-machine review.

## Historical-audit follow-up — 2026-12-10

The revised project was checked using the existing isolated Python 3.12 environment. Nine capstone, 18 corporate and 12 investment tests passed, including selected FY2025 filing-anchor checks and the expense/D&A sensitivity. The historical input and source snapshots still match their recorded hashes. This is not a new independent-person cold run.

## AI committee-workflow checks — 2026-12-10

The revised local workflow passed 11 capstone tests, 18 corporate tests and 12 investment tests in the existing isolated Python 3.12 environment. The workflow fixtures are synthetic; no real Purdue response or human challenge was performed during that test run. A later manual response is documented in `purdue-ai-review.md`. This is not a new independent cold run.

## Testable gate follow-up

The revised conditional gate and source-readiness workflow passed 14 capstone tests, 18 corporate tests and 12 investment tests using the existing Python 3.12 environment. Tests cover passing, failing, missing and contradictory scenario inputs and missing or incomplete source-review evidence. This is not an independent-person cold review.

## Financial-evidence revision checks

The revised financial engine and documented scenarios were checked using the existing Python 3.12 environment; 19 capstone tests, 18 corporate tests and 12 investment tests passed. Historical clean-install records above refer to earlier snapshots and are not a fresh independent review of the revised model.
