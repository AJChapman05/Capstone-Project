"""Historical integration: corporate gate I selected plus mandate review."""
import json
import hashlib
import math
from pathlib import Path
from corporate import analysis as corp
from investment import analysis as inv

ROOT = Path(__file__).resolve().parent
CUTOFF = '2026-10-19T16:00:00-04:00'
REVIEWED_FILES = frozenset({'corporate/analysis.py', 'corporate/data/historical/verified.json',
    'corporate/data/assumptions/approved.json', 'evidence/starbucks-source-ledger.md',
    'evidence/starbucks-assumptions.md', 'evidence/starbucks-validation.md',
    'evidence/starbucks-cold-run.md', 'evidence/starbucks-prior-visible.json'})


def reviewed_snapshot_matches(root, reviewed):
    """A missing or incomplete manifest cannot establish the reviewed snapshot."""
    if not isinstance(reviewed, dict) or set(reviewed) != REVIEWED_FILES:
        return False
    return all(isinstance(digest, str) and len(digest) == 64 and (root / path).is_file()
               and hashlib.sha256((root / path).read_bytes()).hexdigest() == digest
               for path, digest in reviewed.items())


def gate(cases, evidence):
    """Fail closed; evidence flags must be explicitly verified, never inferred."""
    required = ('available_at_cutoff', 'relevant', 'consistent', 'reconciled')
    if not isinstance(evidence, dict) or any(evidence.get(k) is not True for k in required):
        return {'status': 'NOT TESTABLE', 'blocks_proposal': True,
                'reason': 'Required evidence is missing, stale, contradictory, unavailable at cutoff, or unreconciled.'}
    return scenario_gate(cases)


def scenario_gate(cases):
    """Test modeled cash against the floor; not a claim about source quality."""
    if not isinstance(cases, dict):
        return {'status': 'NOT TESTABLE', 'blocks_proposal': True, 'reason': 'Forecast cases missing.'}
    failures = []
    for name in ('base', 'low'):
        rows = cases.get(name)
        if not isinstance(rows, list) or len(rows) != 5:
            return {'status': 'NOT TESTABLE', 'blocks_proposal': True, 'reason': name + ' requires five forecast years.'}
        if any(not isinstance(row, dict) for row in rows) or [row.get('year') for row in rows] != [2026, 2027, 2028, 2029, 2030]:
            return {'status': 'NOT TESTABLE', 'blocks_proposal': True, 'reason': 'Forecast years are missing, repeated, or inconsistent.'}
        for row in rows:
            if not isinstance(row, dict) or type(row.get('year')) is not int or type(row.get('met')) is not bool or type(row.get('cash')) not in (int, float) or type(row.get('minimum')) not in (int, float) or not math.isfinite(row['cash']) or not math.isfinite(row['minimum']):
                return {'status': 'NOT TESTABLE', 'blocks_proposal': True, 'reason': 'Missing or invalid liquidity result.'}
            if row['met'] != (row['cash'] >= row['minimum'] - corp.TOLERANCE):
                return {'status': 'NOT TESTABLE', 'blocks_proposal': True, 'reason': 'Cash and liquidity status contradict.'}
            if not row['met']:
                failures.append({'case': name, 'year': row['year'], 'cash_usd_m': row['cash'], 'minimum_usd_m': row['minimum']})
    return {'status': 'FAIL' if failures else 'PASS', 'blocks_proposal': bool(failures), 'failures': failures,
            'reason': 'Base and low must meet the floor in all five years.'}



def assess_source_readiness(record, root=ROOT):
    """Validate documented review assertions; this does not certify their truth."""
    required = ('expense_da', 'restructuring', 'financing_availability')
    if not isinstance(record, dict) or set(record) != set(required):
        return {'status': 'NOT VERIFIED', 'blocks_proposal': True, 'reason': 'Source review record is missing or incomplete.'}
    pending = []
    for key in required:
        row = record[key]
        if not isinstance(row, dict) or row.get('reconciled') is not True:
            pending.append(key)
            continue
        if not all(isinstance(row.get(k), str) and row[k].strip() for k in ('reviewer', 'date', 'rationale')):
            pending.append(key)
            continue
        refs = row.get('evidence_paths')
        if not isinstance(refs, list) or not refs:
            pending.append(key)
            continue
        safe = True
        for ref in refs:
            if not isinstance(ref, str) or not ref.strip():
                safe = False
                break
            path = (root / ref).resolve()
            if not path.is_relative_to(root.resolve()) or not path.is_file():
                safe = False
                break
        if not safe:
            pending.append(key)
    if pending:
        return {'status': 'NOT VERIFIED', 'blocks_proposal': True,
                'reason': 'Reconciliation evidence is incomplete: ' + ', '.join(pending) + '.'}
    return {'status': 'REVIEWED', 'blocks_proposal': False,
            'reason': 'Review assertions and evidence paths were supplied. This is a documented self-attestation, not independent proof of source accuracy.'}

def evaluate():
    with (ROOT/'corporate/data/historical/verified.json').open() as f: historical = json.load(f)
    with (ROOT/'corporate/data/assumptions/approved.json').open() as f: assumptions = json.load(f)
    cases = {}
    corporate_forecasts = {}
    for name in ('base', 'low'):
        scenario = corp._apply_overrides(assumptions, assumptions['decision_analysis']['cases'][name].get('overrides', {}))
        result = corp.run_analysis(historical, scenario, _include_decision_analysis=False)
        detailed_rows = []
        for year in result['forecast_years']:
            income = year['income_statement']
            balance = year['balance_sheet']
            cash_flow = year['cash_flow']
            financing = year['financing_policy']
            detailed_rows.append({
                'year': year['year'], 'revenue': income['revenue'],
                'operating_income': income['operating_income'], 'net_income': income['net_income'],
                'interest_expense': income['interest_expense'], 'ending_cash': balance['cash'],
                'capex': cash_flow['capex'], 'revolver_draw': financing['revolver_draw'],
                'revolver_repayment': financing['revolver_repayment'],
                'revolver_draw_balance': financing['revolver_draw_balance'],
                'minimum': financing['minimum_cash'], 'met': financing['minimum_cash_requirement_met']
            })
        corporate_forecasts[name] = detailed_rows
        cases[name] = [{'year': row['year'], 'cash': row['ending_cash'], 'minimum': row['minimum'], 'met': row['met']} for row in detailed_rows]
    # This reviewed snapshot is bound to its source/input hashes. Any alteration
    # requires a new provenance review, not an automatic claim of validity.
    with (ROOT/'evidence/reviewed_hashes.json').open() as f: reviewed = json.load(f)
    intact = reviewed_snapshot_matches(ROOT, reviewed)
    # The scenario test answers whether the specified model cases meet the floor.
    # Source readiness is a separate decision gate and is never inferred from hashes.
    corporate_gate = scenario_gate(cases) if intact else {
        'status': 'NOT TESTABLE', 'blocks_proposal': True,
        'reason': 'The reviewed input snapshot is missing or has changed.'}
    corporate_gate['scope'] = 'Conditional model test under stated assumptions; not verified actual company liquidity.'
    readiness_path = ROOT / 'evidence/source-readiness.json'
    try:
        readiness_record = json.loads(readiness_path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        readiness_record = None
    source_readiness = assess_source_readiness(readiness_record)
    source_readiness['snapshot_hashes_match'] = intact
    if not intact:
        source_readiness.update(status='NOT VERIFIED', blocks_proposal=True, reason='The reviewed input snapshot is missing or has changed.')
    illustrative_gate = corporate_gate
    signal = inv.baa_signal()
    baseline, selection = inv.constrained_portfolio(signal)
    candidate = dict(baseline)
    if candidate['Global equity index fund'] < 0.02:
        raise ValueError('Selected portfolio cannot fund the proposed 2% from global equity.')
    candidate['Global equity index fund'] -= .02
    candidate['Starbucks common stock'] = .02
    base = inv.portfolio_record('Original selected portfolio', baseline)
    proposed = inv.portfolio_record('Hypothetical proposed portfolio — no trade', candidate)
    checks = proposed['mandate_checks']
    stopped = corporate_gate['blocks_proposal'] or source_readiness['blocks_proposal'] or any(v['status'] != 'PASS' for v in checks.values())
    return {'historical_only': True, 'corporate_cutoff': CUTOFF, 'signal_date': str(inv.SIGNAL_DECISION_DATE),
            'signal': signal, 'selection_reason': selection, 'corporate_cases': cases,
            'corporate_historical': {
                'year': historical['year'], 'revenue': historical['income_statement']['revenue'],
                'cost_of_sales': historical['income_statement']['cost_of_sales'],
                'operating_expenses': historical['income_statement']['operating_expenses'],
                'total_operating_expenses': historical['income_statement']['cost_of_sales'] + historical['income_statement']['operating_expenses'],
                'interest_expense': historical['income_statement']['interest_expense'],
                'net_income': historical['income_statement']['net_income'],
                'cash': historical['balance_sheet']['cash'], 'total_debt': historical['balance_sheet']['total_debt'],
                'source': 'corporate/data/historical/verified.json; see evidence/starbucks-source-ledger.md'
            },
            'corporate_forecasts': corporate_forecasts,
            'corporate_gate': corporate_gate, 'illustrative_corporate_gate': illustrative_gate, 'source_readiness': source_readiness, 'reviewed_input_hashes_match': intact,
            'shared_input': {'name': 'Forecast year-end cash and minimum-cash result, base and low',
                'source': 'corporate/data/historical/verified.json; corporate/data/assumptions/approved.json; evidence/starbucks-source-ledger.md (S-001, S-010)',
                'source_period': 'FY2025 historical base; FY2026 Q3 financing evidence; corporate information cutoff ' + CUTOFF,
                'units': 'USD millions; fiscal-year-end cash and minimum floor; pass/fail flag',
                'transformation': 'Reconciled three-statement model forecasts cash after capped financing; each base and low year is compared with the floor I selected. Any failed year blocks the proposed position.',
                'decision_effect': 'Blocks proposed allocation' if stopped else 'Permits only further human review',
                'qualification': 'The corporate gate tests the stated model cases, not actual liquidity. Restructuring timing, tax treatment, operating cost/D&A allocation and future facility access are scenario assumptions. Source readiness is not independently verified.'},
            'student_assumptions': {'minimum_cash_usd_m': assumptions['financing_policy']['minimum_cash'],
                'maximum_revolver_draw_usd_m': assumptions['financing_policy']['maximum_revolver_draw'],
                'financing_interest_rate': assumptions['financing_policy']['interest_rate'],
                'last_new_facility_draw_fiscal_year': assumptions['financing_policy']['last_new_draw_year'],
                'facility_draw_repayment_fiscal_year': assumptions['financing_policy']['repay_draws_in_year'],
                'restructuring_cash_charge_usd_m': assumptions['restructuring_cash_charge'],
                'restructuring_noncash_impairment_usd_m': assumptions['restructuring_noncash_impairment'],
                'operating_expense_pct_revenue_excluding_separately_modeled_da_and_restructuring': assumptions['operating_expense_pct_revenue'],
                'proposal_weight': .02, 'funding': 'Reduce global equity index fund by 2 percentage points',
                'scenario_overrides': {name: assumptions['decision_analysis']['cases'][name].get('overrides', {}) for name in ('base', 'low')}},
            'baseline': base, 'proposal': proposed, 'benchmark': inv.portfolio_record('60/40 comparison only', inv.benchmark_6040()),
            'action': 'BLOCK / DEFER PROPOSED ALLOCATION' if stopped else 'ELIGIBLE FOR FURTHER HUMAN REVIEW',
            'action_conditions': 'A failed or untestable scenario, unverified source readiness, or failed or untestable mandate check blocks the hypothetical position. Passing checks permit further human review, not an automatic trade.',
            'reversal_triggers': 'Reassess if supported corporate evidence or assumptions change, source conflicts are reconciled, and missing mandate evidence becomes available; re-run all checks and seek committee review.',
            'system_decision': 'DEFER decision use pending source/assumption review, unresolved mandate evidence, and independent cold review',
            'limitations': ['Hypothetical position only; no actual trade.', 'S4 and S10 unresolved; 60/40 is a comparison benchmark.', 'Borrowing, turnover, and S9 remain untestable; CPI and sourced costs are missing.', 'SBUX risk and return inputs and five-day redemption evidence are not supplied.', 'Price conflict: Yahoo $97.87 versus Financial Times $98.26; no price-dependent conclusion.', 'FY2026 restructuring is modeled as a timing/tax scenario; actual payments, production-cost depreciation and future facility availability remain unverified.', 'Forecast assumptions are judgments, including a $1,000m cash floor and $2,850m baseline draw cap.', 'Historical snapshot, not current investment advice.'],
            'ai_review': 'A Purdue response for the current $2,850m baseline passed the structural guard. Codex fact-check and challenge were conditionally confirmed by me; source and mandate blockers remain, so system use stays deferred.'}

if __name__ == '__main__':
    out = evaluate()
    (ROOT/'visible_output.json').write_text(json.dumps(out, indent=2, allow_nan=False)+'\n')
    print('Wrote visible_output.json; proposed allocation:', out['action'])
