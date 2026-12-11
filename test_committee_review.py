"""Synthetic fixtures verify guard and workflow; they are not an AI interaction."""
import json
from ai_review import committee_review
from integrated import evaluate


def raw_for(out):
    return json.dumps({'claims': [{'evidence_id':'corporate_gate', 'observed_status':out['corporate_gate']['status']}, {'evidence_id':'issuer_check', 'observed_status':out['proposal']['mandate_checks']['issuer']['status']}], 'finding':'The issuer test and cash evidence address different risks.', 'question':'Which financial evidence still requires review?'})


def test_review_requires_guard_and_explicit_human_challenge():
    out = evaluate()
    assert committee_review(out, '', 'challenge', 'evidence', 'disposition', True)['status'] == 'DEFER'
    raw = raw_for(out)
    assert committee_review(out, raw, '', 'evidence', 'disposition', True)['status'] == 'DEFER'
    assert committee_review(out, raw, 'challenge', 'evidence', 'disposition', False)['status'] == 'DEFER'
    result = committee_review(out, raw, 'Test the claim against the cash forecast.', 'visible_output.json', 'The claim needs committee review.', True)
    assert result['review_complete'] is True
    assert result['status'] == 'REVISE'
    assert result['financial_action'] == out['action']
    assert result['committee_finding'] and result['committee_question']
    assert result['financial_action'] == 'BLOCK / DEFER PROPOSED ALLOCATION'


def test_review_is_rejected_if_evidence_status_changes():
    out = evaluate()
    raw = raw_for(out)
    out['corporate_gate']['status'] = 'PASS'
    assert committee_review(out, raw, 'challenge', 'evidence', 'disposition', True)['status'] == 'DEFER'


def test_preserved_manual_review_is_historical_after_gate_change():
    from pathlib import Path
    from ai_review import prompt_for
    record = json.loads((Path(__file__).resolve().parents[1] / 'docs/purdue-ai-review-record-original.json').read_text())
    out = evaluate()
    assert record['prompt_exact'] != prompt_for(out)
    result = committee_review(out, record['response_exact'], record['student_challenge'], record['evidence_checked'], record['student_disposition'], True)
    assert result['review_complete'] is False
    assert result['financial_action'] == out['action']


def test_previous_manual_review_is_stale_after_financial_revision():
    from pathlib import Path
    from ai_review import prompt_for
    record = json.loads((Path(__file__).resolve().parents[1] / 'docs/purdue-ai-review-record.json').read_text())
    out = evaluate()
    # Same statuses are insufficient when the evidence in the prompt changed.
    assert record['prompt_exact'] != prompt_for(out)
    assert 'gemma4:26b-a4b' in record['model_and_route']
