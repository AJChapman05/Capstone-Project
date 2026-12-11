"""Validation tests for the verified Starbucks project inputs; never use synthetic fixtures."""
import json
from pathlib import Path
import unittest

from analysis import ModelValidationError, run_analysis, validate_base_year


ROOT = Path(__file__).resolve().parents[1]
HISTORICAL_PATH = ROOT / "data/historical/verified.json"
ASSUMPTIONS_PATH = ROOT / "data/assumptions/approved.json"


class VerifiedStarbucksProjectTests(unittest.TestCase):
    def _verified_result(self) -> dict:
        self.assertTrue(HISTORICAL_PATH.exists(), "Missing required verified input: data/historical/verified.json")
        self.assertTrue(ASSUMPTIONS_PATH.exists(), "Missing required approved input: data/assumptions/approved.json")
        try:
            historical = json.loads(HISTORICAL_PATH.read_text(encoding="utf-8"))
            assumptions = json.loads(ASSUMPTIONS_PATH.read_text(encoding="utf-8"))
            return run_analysis(historical, assumptions)
        except (json.JSONDecodeError, ModelValidationError) as exc:
            self.fail(f"Verified Starbucks inputs did not validate: {exc}")

    def test_no_missing_material_inputs(self) -> None:
        self._verified_result()

    def test_historical_reconciliation(self) -> None:
        self.assertTrue(HISTORICAL_PATH.exists(), "Missing required verified input: data/historical/verified.json")
        try:
            validate_base_year(json.loads(HISTORICAL_PATH.read_text(encoding="utf-8")))
        except (json.JSONDecodeError, ModelValidationError) as exc:
            self.fail(f"Verified historical inputs did not reconcile: {exc}")

    def test_five_year_balance_sheet_articulation(self) -> None:
        result = self._verified_result()
        self.assertEqual(len(result["forecast_years"]), 5)
        for year in result["forecast_years"]:
            balance = year["balance_sheet"]
            assets = sum(balance[key] for key in ("cash", "short_term_investments", "accounts_receivable", "inventory", "other_current_assets", "net_ppe", "other_noncurrent_assets"))
            liabilities = sum(balance[key] for key in ("accounts_payable", "accrued_liabilities", "other_liabilities", "total_debt"))
            self.assertAlmostEqual(assets, liabilities + balance["equity"])

    def test_cash_flow_to_cash_tie(self) -> None:
        result = self._verified_result()
        for year in result["forecast_years"]:
            self.assertAlmostEqual(year["cash_flow"]["ending_cash"], year["balance_sheet"]["cash"])

    def test_dcf_monotonicity(self) -> None:
        result = self._verified_result()
        self.assertTrue(result["dcf"]["sensitivity_checks"]["higher_wacc_reduces_enterprise_value"])
        self.assertTrue(result["dcf"]["sensitivity_checks"]["higher_terminal_growth_increases_enterprise_value"])

    def test_fy2025_income_statement_and_cash_flow_d_and_a_remain_distinct(self) -> None:
        result = self._verified_result()
        year_one = result["forecast_years"][0]
        income = year_one["income_statement"]
        self.assertAlmostEqual(income["operating_income"], income["revenue"] - income["cost_of_sales"] - income["operating_expenses"] - income["income_statement_d_and_a"] - income["restructuring_cash_charge"] - income["restructuring_noncash_impairment"])
        dcf_row = result["dcf"]["fcff_forecast"][0]
        effective_tax = income["income_tax_expense"] / income["pretax_income"]
        self.assertAlmostEqual(dcf_row["cash_taxes"], income["operating_income"] * effective_tax)
        self.assertAlmostEqual(dcf_row["fcff"], income["operating_income"] - dcf_row["cash_taxes"] + income["income_statement_d_and_a"] + dcf_row["noncash_impairment_addback"] - dcf_row["capex"] - dcf_row["change_in_nwc"])

    def test_enterprise_to_equity_bridge(self) -> None:
        result = self._verified_result()
        bridge = result["dcf"]["enterprise_to_equity_bridge"]
        expected_equity = (bridge["enterprise_value"] + bridge["cash"] + bridge["short_term_investments"] + bridge["other_non_operating_assets"] - bridge["debt"] - bridge["lease_obligations"] - bridge["noncontrolling_interest"] - bridge["other_material_claims"])
        self.assertAlmostEqual(bridge["equity_value"], expected_equity)
        self.assertAlmostEqual(bridge["implied_value_per_common_share"], bridge["equity_value"] / bridge["common_shares_outstanding"])


if __name__ == "__main__":
    unittest.main()
