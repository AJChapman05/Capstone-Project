import pytest
from review_scenarios import calculate


def test_sensitivities_show_financing_tradeoffs():
    result = calculate()['output']
    assert result['baseline']['failed_years'] == {'base': [2030], 'low': [2029, 2030]}
    assert result['dividends_halved']['failed_years'] == {'base': [], 'low': []}
    assert result['capacity_zero']['failed_years']['base'] == [2027, 2028, 2029, 2030]
    assert result['capacity_1500m']['failed_years']['low'] == [2028, 2029, 2030]


def test_prior_opex_sensitivity_is_distinct_from_reconciled_baseline():
    result = calculate()['output']
    assert result['prior_opex_assumption']['failed_years']['base'] == [2027, 2028, 2029, 2030]
    assert result['baseline']['failed_years']['base'] == [2030]
    assert result['combined_opex_capacity_cash_shock']['scenario_gate'] == 'FAIL'


def test_restructuring_classification_and_timing_sensitivities():
    result = calculate()['output']
    base = result['baseline']['cases']['base'][0]['cash']
    alternative = result['q3_lease_costs_noncash']['cases']['base'][0]['cash']
    assert alternative - base == pytest.approx(54.6, abs=0.02)
    assert result['closure_charge_in_2027']['failed_years'] == {'base': [2030], 'low': [2029, 2030]}


def test_prior_plan_cost_stress_is_additional_not_a_verified_payment():
    result = calculate()['output']
    base = result['baseline']['cases']['base'][-1]['cash']
    stress = result['prior_plan_230_cash_2027']['cases']['base'][-1]['cash']
    assert stress < base
    assert result['prior_plan_230_cash_2027']['scenario_gate'] == 'FAIL'
