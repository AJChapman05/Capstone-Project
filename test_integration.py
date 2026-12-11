import copy
import json
from integrated import evaluate, gate, reviewed_snapshot_matches
from investment import analysis as inv
from ai_review import guard, prompt_for, review_record


def test_actual_cross_component_contradiction():
    out = evaluate()
    assert out['proposal']['mandate_checks']['issuer']['status'] == 'PASS'
    assert out['corporate_gate']['status'] == 'FAIL'
    assert out['source_readiness']['status'] == 'NOT VERIFIED'
    assert out['source_readiness']['blocks_proposal'] is True
    assert out['illustrative_corporate_gate']['status'] == 'FAIL'
    assert out['corporate_gate']['blocks_proposal']
    assert out['action'] == 'BLOCK / DEFER PROPOSED ALLOCATION'
    assert out['baseline']['weights']['Global equity index fund'] == .60
    assert abs(out['proposal']['weights']['Global equity index fund'] - .58) < 1e-12
    assert out['proposal']['weights']['Starbucks common stock'] == .02
    assert out['proposal']['planning_metrics']['status'] == 'NOT ASSESSED'
    assert out['shared_input']['units'].startswith('USD millions')
    assert out['shared_input']['decision_effect'] == 'Blocks proposed allocation'
    assert out['corporate_cutoff'] in out['shared_input']['source_period']


def test_missing_or_incomplete_snapshot_manifest_cannot_pass(tmp_path):
    assert not reviewed_snapshot_matches(tmp_path, {})
    assert not reviewed_snapshot_matches(tmp_path, None)
    assert not reviewed_snapshot_matches(tmp_path, {'corporate/analysis.py': '0' * 64})


def test_missing_stale_contradictory_corporate_evidence_blocks():
    out = evaluate()
    good = dict(available_at_cutoff=True, relevant=True, consistent=True, reconciled=True)
    for key in good:
        bad = dict(good); bad[key] = False
        assert gate(out['corporate_cases'], bad)['status'] == 'NOT TESTABLE'
        assert gate(out['corporate_cases'], bad)['blocks_proposal']
    cases = copy.deepcopy(out['corporate_cases'])
    cases['base'][0]['met'] = False
    assert gate(cases, good)['status'] == 'NOT TESTABLE'
    cases['low'].pop()
    assert gate(cases, good)['blocks_proposal']


def test_each_non_exempt_issuer_aggregated_and_unknown_liquidity_not_counted():
    weights = inv.candidate_a()
    weights['Global equity index fund'] -= .09
    weights['Starbucks common stock'] = .09
    checks = inv.mandate_checks(weights)
    assert checks['issuer']['status'] == 'FAIL'
    assert '0.09' in checks['issuer']['reason']
    assert 'unknown 9.0%' in checks['liquidity']['reason']
    weights['Global equity index fund'] -= .03
    weights['Starbucks common stock'] += .03
    assert inv.mandate_checks(weights)['liquidity']['status'] == 'NOT TESTABLE'


def test_guard_rejects_unknown_evidence_numbers_and_schema():
    out = evaluate()
    assert 'corporate_gate' in prompt_for(out)
    assert not guard('{', out)['accepted']
    claims = [{'evidence_id':'corporate_gate', 'observed_status':out['corporate_gate']['status']}, {'evidence_id':'issuer_check', 'observed_status':out['proposal']['mandate_checks']['issuer']['status']}]
    valid = {'claims': claims, 'finding':'The issuer check passes while liquidity fails.', 'question':'What resolves the conflicting signals?'}
    wrong = copy.deepcopy(valid); wrong['claims'][0]['observed_status'] = 'PASS'
    assert not guard(json.dumps(wrong), out)['accepted']
    unknown = copy.deepcopy(valid); unknown['claims'][0]['evidence_id'] = 'made_up'
    assert not guard(json.dumps(unknown), out)['accepted']
    instruction = copy.deepcopy(valid); instruction['finding'] = 'Buy the proposed position now.'
    assert not guard(json.dumps(instruction), out)['accepted']
    numeric = copy.deepcopy(valid); numeric['finding'] = 'The loss is 5 percent.'
    assert not guard(json.dumps(numeric), out)['accepted']
    raw = json.dumps(valid)
    result = guard(raw, out)
    assert result['accepted'] and result['human_review_required']
    record = json.loads(review_record(out, raw, 'synthetic test fixture', 'test date', 'example challenge', 'example evidence', 'example disposition'))
    assert record['response_exact'] == raw and record['prompt_exact'] == prompt_for(out)


def test_scenario_result_and_source_review_are_distinct(tmp_path):
    from integrated import scenario_gate, assess_source_readiness
    rows = [{'year': year, 'cash': 1200., 'minimum': 1000., 'met': True} for year in range(2026, 2031)]
    cases = {'base': copy.deepcopy(rows), 'low': copy.deepcopy(rows)}
    assert scenario_gate(cases)['status'] == 'PASS'
    assert assess_source_readiness({}, tmp_path)['blocks_proposal'] is True
    evidence = tmp_path / 'review.md'
    evidence.write_text('Evidence for a documented review.')
    record = {key: {'reconciled': True, 'reviewer': 'reviewer', 'date': '2026-12-10', 'rationale': 'Reviewed source and assumptions', 'evidence_paths': ['review.md']} for key in ('expense_da', 'restructuring', 'financing_availability')}
    assert assess_source_readiness(record, tmp_path)['status'] == 'REVIEWED'
    record['expense_da']['evidence_paths'] = ['missing.md']
    assert assess_source_readiness(record, tmp_path)['blocks_proposal'] is True
    record['expense_da']['evidence_paths'] = ['../outside.md']
    assert assess_source_readiness(record, tmp_path)['blocks_proposal'] is True
    cases['low'][0]['cash'] = 900.
    cases['low'][0]['met'] = False
    assert scenario_gate(cases)['status'] == 'FAIL'
    assert scenario_gate({'base': rows})['status'] == 'NOT TESTABLE'
