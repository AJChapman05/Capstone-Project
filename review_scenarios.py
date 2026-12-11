"""Run isolated assumption sensitivities; never overwrite the reviewed base inputs."""
import copy
import json
from pathlib import Path
from corporate import analysis as corp

ROOT = Path(__file__).resolve().parent


def calculate():
    historical = json.loads((ROOT / 'corporate/data/historical/verified.json').read_text())
    original = json.loads((ROOT / 'corporate/data/assumptions/approved.json').read_text())
    scenarios = {
        'baseline': {},
        'capacity_3000m_gross': {'capacity': 3000},
        'capacity_1500m': {'capacity': 1500},
        'capacity_zero': {'capacity': 0},
        'dividends_halved': {'dividend_factor': 0.5},
        'q3_lease_costs_noncash': {'lease_is_noncash': True},
        'closure_charge_in_2027': {'closure_year_2027': True},
        'prior_plan_230_cash_2027': {'prior_plan_cost': True},
        'cash_shock_fy2026': {'shock_year_index': 0},
        'cash_shock_fy2027': {'shock_year_index': 1},
        'prior_opex_assumption': {'use_prior_opex': True},
        'combined_opex_capacity_cash_shock': {'use_prior_opex': True, 'capacity': 1500, 'shock_year_index': 0},
    }
    output = {}
    for label, change in scenarios.items():
        cases = {}
        for name in ('base', 'low'):
            assumptions = corp._apply_overrides(copy.deepcopy(original), original['decision_analysis']['cases'][name].get('overrides', {}))
            if 'capacity' in change:
                assumptions['financing_policy']['maximum_revolver_draw'] = change['capacity']
            if 'dividend_factor' in change:
                assumptions['dividends'] = [x * change['dividend_factor'] for x in assumptions['dividends']]
            if change.get('use_prior_opex'):
                # Restore the pre-reconciliation opex scenario; the revised
                # one-time charges stay in place, so this is a sensitivity,
                # not an exact replay of the archived prior forecast.
                base_old = [0.61, 0.605, 0.60, 0.595, 0.59]
                assumptions['operating_expense_pct_revenue'] = [x + (0.01 if name == 'low' else 0.0) for x in base_old]
            if change.get('lease_is_noncash'):
                # Q3 lease costs mix cash exit costs and ROU amortization.
                # All-noncash is a contrasting bound, not a filing assertion.
                assumptions['restructuring_cash_charge'][0] -= 54.6
                assumptions['restructuring_noncash_impairment'][0] += 54.6
            if change.get('closure_year_2027'):
                # Move the 8-K estimate, not the Q3 recognized charges.
                assumptions['restructuring_cash_charge'][0] -= 200
                assumptions['restructuring_cash_charge'][1] += 200
                assumptions['restructuring_noncash_impairment'][0] -= 100
                assumptions['restructuring_noncash_impairment'][1] += 100
            if change.get('prior_plan_cost'):
                # Stress: treat the 10-Q's estimated further $230m of mixed
                # costs as incremental cash expense in FY2027. This is a
                # conservative assumption, not the filing's payment schedule.
                assumptions['restructuring_cash_charge'][1] += 230
            if 'shock_year_index' in change:
                i = change['shock_year_index']
                # Cash proxy only: encode $200m additional after-tax cash loss
                # through a one-time non-operating expense. The existing tax
                # convention gives an immediate 26% tax benefit; this does not
                # model restructuring accounting, timing, or potential overlap.
                assumptions['non_operating_income_expense'][i] -= 200 / (1 - assumptions['tax_rate'][i])
            result = corp.run_analysis(historical, assumptions, _include_decision_analysis=False)
            cases[name] = [{'year': y['year'], 'cash': round(y['balance_sheet']['cash'], 2),
                            'minimum': y['financing_policy']['minimum_cash'],
                            'met': y['financing_policy']['minimum_cash_requirement_met'],
                            'draw': round(y['financing_policy']['revolver_draw'], 2)} for y in result['forecast_years']]
        # Recompute statuses from unrounded results, not rounded presentation.
        failed = {k: [x['year'] for x in v if not x['met']] for k, v in cases.items()}
        output[label] = {'cases': cases, 'failed_years': failed,
                         'scenario_gate': 'FAIL' if any(failed.values()) else 'PASS'}
    return {'scope': 'Illustrative scenario calculations, not reconciled cash flows or verified capacity.',
            'cash_shock': 'Additional one-time $200m after-tax cash proxy beyond the baseline FY2026 pretax restructuring charge; assumes immediate 26% tax benefit and no overlap. Not a source-backed payment schedule.',
            'opex_proxy': 'Prior 61% starting operating-expense ratio is retained only as a sensitivity; revised baseline excludes the FY2025 separately reported D&A and restructuring expense. Production-cost depreciation allocation remains unknown.',
            'prior_plan_stress': 'The $230m prior-plan scenario assumes all estimated mixed costs are incremental FY2027 cash expense with immediate modeled tax effects; this is not a verified cash schedule.',
            'output': output}


if __name__ == '__main__':
    result = calculate()
    (ROOT / 'evidence/assumption-sensitivity.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Wrote evidence/assumption-sensitivity.json')
