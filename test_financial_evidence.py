"""Reconciliation tests for disclosed, assumption-based restructuring scenarios."""
import copy
import json
from pathlib import Path
import pytest
from corporate.analysis import run_analysis, ModelValidationError

ROOT = Path(__file__).resolve().parents[1]


def inputs():
    return (json.loads((ROOT / 'corporate/data/historical/verified.json').read_text()),
            json.loads((ROOT / 'corporate/data/assumptions/approved.json').read_text()))


def test_cash_and_noncash_restructuring_are_separately_reconciled():
    historical, assumptions = inputs()
    no_charge = copy.deepcopy(assumptions)
    no_charge['restructuring_cash_charge'] = [0.] * 5
    no_charge['restructuring_noncash_impairment'] = [0.] * 5
    base = run_analysis(historical, assumptions, _include_decision_analysis=False)['forecast_years'][0]
    control = run_analysis(historical, no_charge, _include_decision_analysis=False)['forecast_years'][0]
    assert base['income_statement']['restructuring_cash_charge'] == 355
    assert base['income_statement']['restructuring_noncash_impairment'] == 360.8
    assert base['cash_flow']['noncash_impairment_addback'] == 360.8
    assert control['balance_sheet']['net_ppe'] - base['balance_sheet']['net_ppe'] == pytest.approx(360.8)
    # The model assumes an immediate 26% tax benefit on both items. With no
    # marginal draw in this case the net modeled cash difference is 355 - 26% × 715.8 = $168.892m.
    assert control['balance_sheet']['cash'] - base['balance_sheet']['cash'] == pytest.approx(168.892)


def test_no_new_year_end_draws_after_facility_limit():
    historical, assumptions = inputs()
    assumptions['financing_policy']['maximum_revolver_draw'] = 100000
    assumptions['financing_policy']['last_new_draw_year'] = 2025
    result = run_analysis(historical, assumptions, _include_decision_analysis=False)
    assert all(row['financing_policy']['revolver_draw'] == 0 for row in result['forecast_years'])
    assumptions['financing_policy']['last_new_draw_year'] = '2029'
    with pytest.raises(ModelValidationError):
        run_analysis(historical, assumptions, _include_decision_analysis=False)


def test_modeled_facility_draws_are_repaid_at_maturity_without_refinancing():
    historical, assumptions = inputs()
    result = run_analysis(historical, assumptions, _include_decision_analysis=False)
    prior, maturity = result['forecast_years'][-2:]
    assert prior['financing_policy']['revolver_draw_balance'] > 0
    assert maturity['financing_policy']['revolver_repayment'] == pytest.approx(prior['financing_policy']['revolver_draw_balance'])
    assert maturity['financing_policy']['revolver_draw'] == 0
    assert maturity['financing_policy']['revolver_draw_balance'] == pytest.approx(0)
    assert maturity['cash_flow']['financing_policy_repayment'] == pytest.approx(maturity['financing_policy']['revolver_repayment'])
    assert maturity['balance_sheet']['total_debt'] == pytest.approx(prior['balance_sheet']['total_debt'] - maturity['financing_policy']['revolver_repayment'])
