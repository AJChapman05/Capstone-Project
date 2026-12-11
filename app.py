import json
from pathlib import Path
import streamlit as st
from integrated import evaluate
from ai_review import prompt_for, guard, call_genai, review_record, committee_review

st.set_page_config(page_title='FIN 43900 historical committee review', layout='wide')
st.title('Starbucks financial review and portfolio decision')
st.caption('Historical case for education only; not investment advice. The proposed Starbucks position is hypothetical; no trade was made.')
try:
    data = evaluate()
except Exception as exc:
    st.error('BLOCKED: required inputs or model checks failed: ' + str(exc))
    st.stop()

fmt_m = lambda value: f'${value:,.1f}m'
saved_review_path = Path(__file__).resolve().parent / 'docs' / 'purdue-ai-review-record.json'
saved_review_complete = False
saved_review_status = 'MISSING'
saved_review_message = 'No saved current AI review is available.'
saved_review = None
saved_committee = None
if saved_review_path.exists():
    try:
        saved_review = json.loads(saved_review_path.read_text(encoding='utf-8'))
        if saved_review.get('prompt_exact') != prompt_for(data):
            saved_review_status = 'STALE'
            saved_review_message = 'The saved review is for a different prompt or evidence snapshot.'
        else:
            saved_committee = committee_review(
                data, saved_review.get('response_exact', ''),
                saved_review.get('student_challenge', ''),
                saved_review.get('evidence_checked', ''),
                saved_review.get('student_disposition', ''),
                saved_review.get('committee_review', {}).get('review_complete') is True
            )
            saved_review_complete = saved_committee['review_complete']
            saved_review_status = 'COMPLETE' if saved_review_complete else 'BLOCKED'
            saved_review_message = 'The current AI response passed the guard and the human challenge, evidence check, disposition, and confirmation are recorded.' if saved_review_complete else saved_committee['reason']
    except (OSError, ValueError, TypeError, AttributeError):
        saved_review_status = 'INVALID'
        saved_review_message = 'The saved AI review record could not be read or validated.'

st.caption(f"Corporate information cutoff: {data['corporate_cutoff']}  |  Investment signal date: {data['signal_date']}")
st.subheader('Decision and committee ask')
allocation_col, system_col = st.columns(2)
with allocation_col:
    st.error('**Allocation recommendation**\n\n' + data['action'])
with system_col:
    st.warning('**System-use recommendation**\n\n' + data['system_decision'])
st.info('**Committee ask:** Review my assumptions and sensitivity results, provide the missing mandate and financing evidence, and defer both the proposed allocation and system use until the evidence supports reconsideration.')
if saved_review_complete:
    st.success('**AI review gate: COMPLETE.** A current guarded response and my documented challenge, evidence check, disposition, and confirmation unlock the committee-consideration package below. This does not approve the allocation or system use.')
else:
    st.warning(f'**AI review gate: {saved_review_status} — committee consideration is blocked.** {saved_review_message} Complete and document a current guarded review to unlock that step. The financial and mandate gates independently continue to control the allocation decision.')
st.caption(data['action_conditions'] + ' A completed AI review organizes an issue for committee consideration; it cannot clear a failed financial gate, unverified source readiness, or failed/untestable mandate check.')
st.write('**Reversal triggers:**', data['reversal_triggers'])

base_failures = [row['year'] for row in data['corporate_cases']['base'] if not row['met']]
low_failures = [row['year'] for row in data['corporate_cases']['low'] if not row['met']]
issuer_status = data['proposal']['mandate_checks']['issuer']['status']
c1, c2, c3 = st.columns(3)
c1.metric('Starbucks cash-floor gate', data['corporate_gate']['status'], f"Base fails: {', '.join(map(str, base_failures)) or 'none'}")
c2.metric('Source readiness', data['source_readiness']['status'], 'Separate evidence gate')
c3.metric('Proposed issuer limit', issuer_status, '2% proposed vs. 8% limit')

st.subheader('Starbucks reported financial position — FY2025')
history = data['corporate_historical']
h1, h2, h3, h4 = st.columns(4)
h1.metric('Revenue', fmt_m(history['revenue']))
h2.metric('Total operating expenses', fmt_m(history['total_operating_expenses']))
h3.metric('Net earnings', fmt_m(history['net_income']))
h4.metric('Cash / total debt', f"{fmt_m(history['cash'])} / {fmt_m(history['total_debt'])}")
history_rows = [
    {'FY2025 reported measure': 'Revenue', 'USD millions': history['revenue']},
    {'FY2025 reported measure': 'Cost of sales', 'USD millions': history['cost_of_sales']},
    {'FY2025 reported measure': 'Other operating expenses (includes separately reported D&A and restructuring)', 'USD millions': history['operating_expenses']},
    {'FY2025 reported measure': 'Total operating expenses', 'USD millions': history['total_operating_expenses']},
    {'FY2025 reported measure': 'Interest expense', 'USD millions': history['interest_expense']},
    {'FY2025 reported measure': 'Net earnings, including noncontrolling interests', 'USD millions': history['net_income']},
    {'FY2025 reported measure': 'Year-end cash', 'USD millions': history['cash']},
    {'FY2025 reported measure': 'Total debt', 'USD millions': history['total_debt']},
]
st.dataframe(history_rows, hide_index=True, use_container_width=True)
st.caption('Reported historical base from corporate/data/historical/verified.json; source mapping is in evidence/starbucks-source-ledger.md. Amounts are USD millions. Historical expense aggregate includes separately presented D&A and restructuring; see the reconciliation before comparing it with forecast assumptions.')

st.subheader('Starbucks forecast — base and low cases')
st.caption('Model output under my selected assumptions, not Starbucks guidance or verified actual liquidity. Cash floor: ' + fmt_m(data['student_assumptions']['minimum_cash_usd_m']) + '.')
forecast_rows = []
for scenario in ('base', 'low'):
    for row in data['corporate_forecasts'][scenario]:
        forecast_rows.append({
            'Case': scenario.title(), 'Fiscal year': row['year'],
            'Revenue ($m)': round(row['revenue'], 1), 'Operating income ($m)': round(row['operating_income'], 1),
            'Net income ($m)': round(row['net_income'], 1), 'Year-end cash ($m)': round(row['ending_cash'], 1),
            'Revolver balance ($m)': round(row['revolver_draw_balance'], 1),
            'Cash-floor check': 'PASS' if row['met'] else 'FAIL'
        })
st.dataframe(forecast_rows, hide_index=True, use_container_width=True)
failures = data['corporate_gate'].get('failures', [])
if failures:
    st.error('Cash-floor failures under the selected scenarios')
    st.dataframe([{'Case': item['case'].title(), 'Fiscal year': item['year'], 'Forecast cash ($m)': round(item['cash_usd_m'], 1), 'Required floor ($m)': round(item['minimum_usd_m'], 1)} for item in failures], hide_index=True, use_container_width=True)
st.caption(data['corporate_gate']['scope'])

st.subheader('Why source readiness is not verified')
st.write(data['source_readiness']['reason'])
st.caption('Matching snapshot hashes establish file identity only; they do not verify future restructuring payments, expense/D&A classification, or future financing availability.')
with st.expander('Source, period, units and transformation'):
    source_rows = [
        {'Field': 'Shared input', 'Details': data['shared_input']['name']},
        {'Field': 'Sources', 'Details': data['shared_input']['source']},
        {'Field': 'Source period and cutoff', 'Details': data['shared_input']['source_period']},
        {'Field': 'Units', 'Details': data['shared_input']['units']},
        {'Field': 'Transformation', 'Details': data['shared_input']['transformation']},
        {'Field': 'Decision effect', 'Details': data['shared_input']['decision_effect']},
        {'Field': 'Qualification', 'Details': data['shared_input']['qualification']},
    ]
    st.dataframe(source_rows, hide_index=True, use_container_width=True)

st.subheader('My forecast assumptions')
a = data['student_assumptions']
assumption_rows = [
    {'Assumption': 'Minimum year-end cash', 'Value': fmt_m(a['minimum_cash_usd_m'])},
    {'Assumption': 'Maximum modeled revolver draw', 'Value': fmt_m(a['maximum_revolver_draw_usd_m'])},
    {'Assumption': 'Financing interest rate', 'Value': f"{a['financing_interest_rate']:.1%}"},
    {'Assumption': 'Last year with new facility draws', 'Value': str(a['last_new_facility_draw_fiscal_year'])},
    {'Assumption': 'Modeled draw repayment year', 'Value': str(a['facility_draw_repayment_fiscal_year'])},
    {'Assumption': 'Funding for proposed 2% position', 'Value': a['funding']},
]
st.dataframe(assumption_rows, hide_index=True, use_container_width=True)
low = a['scenario_overrides']['low']
assumption_year_rows = []
for i in range(5):
    assumption_year_rows.append({
        'Fiscal year': 2026 + i,
        'Base operating-expense ratio': f"{a['operating_expense_pct_revenue_excluding_separately_modeled_da_and_restructuring'][i]:.2%}",
        'Low operating-expense ratio': f"{low['operating_expense_pct_revenue'][i]:.2%}",
        'Low revenue growth': f"{low['revenue_growth'][i]:.2%}",
        'Low gross margin': f"{low['gross_margin'][i]:.2%}",
        'Low capex / revenue': f"{low['capex_pct_revenue'][i]:.2%}",
        'Cash restructuring charge ($m)': a['restructuring_cash_charge_usd_m'][i],
        'Noncash impairment ($m)': a['restructuring_noncash_impairment_usd_m'][i],
    })
with st.expander('Annual operating and restructuring assumptions'):
    st.dataframe(assumption_year_rows, hide_index=True, use_container_width=True)
    st.caption('These are analyst-selected scenario inputs. The restructuring classification, timing, tax treatment, and asset allocation are not source-verified.')

st.subheader('Portfolio comparison')
base_weights = data['baseline']['weights']
proposal_weights = data['proposal']['weights']
portfolio_rows = []
for holding in dict.fromkeys([*base_weights, *proposal_weights]):
    original = base_weights.get(holding, 0.0)
    proposed = proposal_weights.get(holding, 0.0)
    portfolio_rows.append({'Holding': holding, 'Original selected': f'{original:.1%}', 'Hypothetical proposal': f'{proposed:.1%}', 'Change (percentage points)': f'{(proposed-original)*100:+.1f}'})
st.dataframe(portfolio_rows, hide_index=True, use_container_width=True)

st.subheader('Portfolio mandate checks')
mandate_rows = []
for name, original in data['baseline']['mandate_checks'].items():
    proposed = data['proposal']['mandate_checks'][name]
    mandate_rows.append({'Check': name.replace('_', ' ').title(), 'Original status': original['status'], 'Proposed status': proposed['status'], 'Proposed result': proposed['reason']})
st.dataframe(mandate_rows, hide_index=True, use_container_width=True)
st.subheader('60/40 comparison benchmark — not a constraint')
st.dataframe([{'Holding': holding, 'Weight': f'{weight:.1%}'} for holding, weight in data['benchmark']['weights'].items()], hide_index=True, use_container_width=True)

st.subheader('Other limitations')
for item in data['limitations']:
    st.write('- ' + item)

st.subheader('Financing and restructuring sensitivities')
sensitivity_path = Path(__file__).resolve().parent / 'evidence' / 'assumption-sensitivity.json'
if sensitivity_path.exists():
    sensitivity = json.loads(sensitivity_path.read_text(encoding='utf-8'))
    st.caption(sensitivity['scope'] + ' ' + sensitivity['cash_shock'])
    st.caption(sensitivity['opex_proxy'])
    st.caption(sensitivity['prior_plan_stress'])
    st.dataframe([{'Scenario': name.replace('_', ' '), 'Base failed years': ', '.join(map(str, result['failed_years']['base'])) or 'None', 'Low failed years': ', '.join(map(str, result['failed_years']['low'])) or 'None', 'Illustrative gate': result['scenario_gate']} for name, result in sensitivity['output'].items()], hide_index=True, use_container_width=True)
else:
    st.warning('Sensitivity output is missing. Run `python review_scenarios.py`.')

st.subheader('Guarded generative-AI review')
st.caption('The AI review is load-bearing for the committee-consideration step: the current response must pass the claim-status guard, then I must document the challenge, checked evidence, disposition, and confirmation. The AI review does not replace or override the deterministic financial and mandate gates.')
if saved_committee and saved_review_complete:
    st.success('Saved current review is complete and unlocks committee consideration only. Financial and mandate blockers remain in force.')
    st.write('**AI finding:**', saved_committee['committee_finding'])
    st.write('**Committee question:**', saved_committee['committee_question'])
    st.write('**Accepted challenge:**', saved_committee['reviewer_challenge'])
    st.write('**Evidence checked:**', saved_committee['evidence_checked'])
    st.write('**Disposition:**', saved_committee['reviewer_disposition'])
    st.caption(saved_committee['warning'])
elif saved_review_status in {'STALE', 'INVALID'}:
    st.warning(saved_review_message + ' It does not unlock committee consideration.')
elif saved_review_status == 'BLOCKED':
    st.warning('Saved review does not unlock committee consideration: ' + saved_review_message)
else:
    st.info('Committee-consideration step is blocked until a current AI response passes the guard and I document and confirm my review.')

with st.expander('Open a new AI review', expanded=False):
    st.caption('Use this workflow when you have changed the evidence or need a new response. A saved, current review is shown above; empty fields here do not change that review.')
    prompt = prompt_for(data)
    st.text_area('Exact prompt for API or manual fallback', prompt, height=180)
    model = st.text_input('Purdue GenAI Studio accessible model ID')
    if st.button('Request Purdue GenAI Studio review'):
        try:
            st.session_state['ai_raw'] = call_genai(data, model)
        except Exception as exc:
            st.error('AI request failed. Use the exact prompt and manual fallback; do not treat a failed request as a completed review. ' + type(exc).__name__)
    raw = st.text_area('Paste exact AI output or inspect API response', value=st.session_state.get('ai_raw', ''), height=160)
    if st.button('Check AI output'):
        st.json(guard(raw, data))
        st.info('A passing guard checks format and claim statuses only. Review the facts and document a substantive challenge or correction.')
    st.write('For a new review, record the model and route, interaction date, your challenge, evidence checked, and disposition. Never include credentials.')
    route = st.text_input('Actual route and model/version used')
    review_date = st.text_input('Interaction date (YYYY-MM-DD)')
    challenge = st.text_area('Your challenge or correction of the actual AI output')
    checked = st.text_area('Evidence you checked (file paths or source links)')
    disposition = st.text_area('Your validation and disposition')
    confirmed = st.checkbox('I checked the response against the cited evidence and entered my own challenge and disposition.')
    if raw.strip():
        verdict = guard(raw, data)
        if not verdict['accepted']:
            st.warning('The new response does not pass the current guard: ' + verdict['reason'])
        elif all(value.strip() for value in (challenge, checked, disposition)) and confirmed:
            committee = committee_review(data, raw, challenge, checked, disposition, confirmed)
            st.subheader('New committee review package')
            if committee['review_complete']:
                st.success('AI review gate COMPLETE — this unlocks the documented issue for committee consideration only; financial and mandate gates still control the allocation decision.')
                st.write('**AI finding:**', committee['committee_finding'])
                st.write('**Question for the committee:**', committee['committee_question'])
                st.write('**Reviewer challenge:**', committee['reviewer_challenge'])
                st.write('**Evidence checked:**', committee['evidence_checked'])
                st.write('**Disposition:**', committee['reviewer_disposition'])
                st.write('**Financial action remains:**', committee['financial_action'])
                st.caption(committee['warning'])
        else:
            st.warning('Committee-consideration step remains BLOCKED. The AI response passes the structural guard, but I still need to complete and confirm the challenge, evidence check, and disposition.')
    if all(value.strip() for value in (raw, route, review_date, challenge, checked, disposition)):
        record = json.loads(review_record(data, raw, route, review_date, challenge, checked, disposition))
        record['committee_review'] = committee_review(data, raw, challenge, checked, disposition, confirmed)
        st.download_button('Download exact AI review record', json.dumps(record, indent=2, ensure_ascii=False), file_name='ai-review-record.json', mime='application/json')
        st.caption('Review the download for sensitive data and place it in docs/ if appropriate. A download does not prove the challenge or complete the submission automatically.')
