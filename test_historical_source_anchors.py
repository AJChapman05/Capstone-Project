"""Selected FY2025 10-K anchors, USD millions; see docs/starbucks-historical-audit.md."""
import json
from pathlib import Path
import pytest


def test_fy2025_filing_anchors_and_derived_expense_mapping():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / 'corporate/data/historical/verified.json').read_text())
    income, balance = data['income_statement'], data['balance_sheet']
    assert data['year'] == 2025
    assert income['revenue'] == pytest.approx(37184.4)
    assert income['cost_of_sales'] == pytest.approx(11658.2)
    assert income['operating_expenses'] == pytest.approx(34495.6 - 11658.2)
    assert income['non_operating_income_expense'] == pytest.approx(247.8 + 113.3)
    assert income['net_income'] == pytest.approx(1856.7)
    assert balance['cash'] == pytest.approx(3219.8)
    assert balance['net_ppe'] == pytest.approx(8493.5)
    assert balance['total_debt'] == pytest.approx(1498.9 + 14575.9)
    assert balance['equity'] == pytest.approx(-8089.2)
    assert (income['operating_expenses'] - 1684.7) / income['revenue'] == pytest.approx(0.56887, abs=0.00002)
