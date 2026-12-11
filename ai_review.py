"""Guarded Purdue GenAI Studio evidence review; no credentials are written."""
import json
import os
import re
import urllib.request

ENDPOINT = 'https://genai.rcac.purdue.edu/api/chat/completions'


def evidence_for(output):
    return {'corporate_gate': output['corporate_gate']['status'],
            'issuer_check': output['proposal']['mandate_checks']['issuer']['status'],
            'action': output['action'], 'limitations': output['limitations'],
            'source_readiness': output['source_readiness']['status'],
            'cash_floor_scenarios': output['corporate_cases'],
            'restructuring_scenario': {'cash_charge_usd_m': output['student_assumptions']['restructuring_cash_charge_usd_m'], 'noncash_impairment_usd_m': output['student_assumptions']['restructuring_noncash_impairment_usd_m']},
            'dates': {'corporate': output['corporate_cutoff'], 'signal': output['signal_date']}}


def prompt_for(output):
    return ('Review this committee evidence, checking whether the source facts are represented accurately and whether '
            'the model separates reported facts from assumptions. Identify one material cross-component omission or '
            'unsupported inference, explain why it matters, and ask one focused question for human review. '
            'Do not treat NOT VERIFIED as proof that a source fact is false; distinguish a conditional forecast failure '
            'from actual company performance. Do not claim you independently opened or verified a source unless the '
            'evidence below supports that. Never invent facts or propose a trade. Return JSON only with exactly this '
            'schema: {"claims":[{"evidence_id":"corporate_gate","observed_status":"FAIL"}, '
            '{"evidence_id":"issuer_check","observed_status":"PASS"}],"finding":"...","question":"..."}. '
            'Use the actual supplied status for both claims. Keep finding and question free of numbers and investment '
            'instructions. Primary source references and established facts for assessment: Starbucks FY2025 Form 10-K '
            'https://www.sec.gov/Archives/edgar/data/829224/000082922425000114/sbux-20250928.htm reports revenue '
            '$37,184.4m, total operating expenses $34,495.6m, separately presented D&A $1,684.7m, and restructuring '
            '$892m; some production depreciation is included in product costs and is not quantified. FY2026 Q3 Form 10-Q '
            'https://www.sec.gov/Archives/edgar/data/829224/000082922426000130/sbux-20260628.htm reports $415.8m of '
            'charges across FY2025/FY2026 plan vintages, with combined disposal/impairment $260.8m, employee costs '
            '$100.4m, and mixed lease/ROU costs $54.6m; it estimates a further $230m across the remainder of FY2026 and '
            'first half FY2027. Its $3bn revolver has a $150m letter-of-credit sublimit, matures June 13, 2030, and had '
            'no revolver or commercial-paper borrowings at June 28; this does not establish October or future availability. '
            'The September 2026 Form 8-K https://www.sec.gov/Archives/edgar/data/829224/000082922426000145/sbux-20260922.htm '
            'estimates about $300m of new charges, about $200m cash and $100m noncash, with substantial FY2026 timing. '
            'These filings do not give a complete future cash, tax, overlap or asset-allocation schedule. The model assumes '
            'same-year treatment and tax effects and uses a conservative $2.85bn draw cap by deducting the entire LC '
            'sub-limit; actual LC use is not disclosed. FRED BAA is a monthly seasoned Baa yield, not a credit spread: '
            'https://fred.stlouisfed.org/series/BAA. Current deterministic/model evidence: ' +
            json.dumps(evidence_for(output), sort_keys=True))


def guard(raw, output):
    try:
        obj = json.loads(raw)
    except (TypeError, ValueError):
        return {'accepted': False, 'reason': 'Invalid JSON.'}
    if not isinstance(obj, dict) or set(obj) != {'claims', 'finding', 'question'}:
        return {'accepted': False, 'reason': 'Unexpected schema.'}
    claims = obj['claims']
    if not isinstance(claims, list) or len(claims) != 2:
        return {'accepted': False, 'reason': 'Both cross-component status claims are required.'}
    expected = evidence_for(output)
    seen = set()
    for claim in claims:
        if not isinstance(claim, dict) or set(claim) != {'evidence_id', 'observed_status'}:
            return {'accepted': False, 'reason': 'Invalid claim schema.'}
        name = claim['evidence_id']
        if not isinstance(name, str) or name not in {'corporate_gate', 'issuer_check'} or name in seen:
            return {'accepted': False, 'reason': 'Unknown, duplicate, or unsupported evidence ID.'}
        if claim['observed_status'] != expected[name]:
            return {'accepted': False, 'reason': 'Claim contradicts the current deterministic result: ' + name}
        seen.add(name)
    if seen != {'corporate_gate', 'issuer_check'}:
        return {'accepted': False, 'reason': 'Both cross-component statuses are required.'}
    for key in ('finding', 'question'):
        if not isinstance(obj[key], str) or not 10 <= len(obj[key]) <= 600 or re.search(r'\d', obj[key]):
            return {'accepted': False, 'reason': 'Invalid length or unsupported numeric claim.'}
        if re.search(r'\b(buy|purchase|sell|trade|allocate|initiate|approve|guarantee)\b', obj[key], re.I):
            return {'accepted': False, 'reason': 'Investment instruction or unsupported certainty.'}
    # Deterministic guard cannot establish semantic truth: review is always required.
    return {'accepted': True, 'human_review_required': True, 'finding': obj,
            'warning': 'Status claims checked; prose may still be unsupported or contradictory. Human validation is required.'}


def call_genai(output, model):
    key = os.environ.get('GENAI_API_KEY')
    if not key or not model.strip():
        raise ValueError('Set GENAI_API_KEY in the environment and supply an accessible model ID.')
    body = json.dumps({'model': model, 'messages': [{'role': 'user', 'content': prompt_for(output)}], 'stream': False}).encode()
    request = urllib.request.Request(ENDPOINT, data=body, headers={'Authorization': 'Bearer '+key, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.load(response)
    if not isinstance(result, dict):
        raise ValueError('No API response object; check rate limits and retry later.')
    return result['choices'][0]['message']['content']


def review_record(output, raw, model, date, challenge, evidence_checked, disposition):
    """Prepare a user-authored record; saving and factual validation are human actions."""
    fields = (raw, model, date, challenge, evidence_checked, disposition)
    if any(not isinstance(value, str) or not value.strip() for value in fields):
        raise ValueError('All review fields are required; do not invent a challenge.')
    return json.dumps({'prompt_exact': prompt_for(output), 'response_exact': raw,
                       'model_and_route': model, 'interaction_date': date,
                       'guard_result': guard(raw, output), 'student_challenge': challenge,
                       'evidence_checked': evidence_checked, 'student_disposition': disposition,
                       'review_note': 'User-supplied account; not verified automatically.'}, indent=2, ensure_ascii=False)


def committee_review(output, raw, challenge, evidence_checked, disposition, human_confirmed):
    """Assemble a human-reviewed AI finding; never override deterministic gates.

    Confirmation is an explicit user assertion, not proof of factual accuracy.
    A revised data snapshot is guarded again on every call.
    """
    blocked = {'status': 'DEFER', 'review_complete': False,
               'reason': 'A guarded AI response and a documented, explicitly confirmed human challenge are required.',
               'financial_action': output['action'], 'committee_finding': None, 'committee_question': None}
    verdict = guard(raw, output)
    if not verdict['accepted']:
        return {**blocked, 'reason': 'AI output is missing or failed the guard: ' + verdict['reason']}
    if not all(isinstance(x, str) and x.strip() for x in (challenge, evidence_checked, disposition)):
        return {**blocked, 'reason': 'Record a substantive challenge, the evidence checked, and a disposition.'}
    if human_confirmed is not True:
        return {**blocked, 'reason': 'The reviewer must explicitly confirm the review and disposition.'}
    finding = verdict['finding']
    return {
        'status': 'REVISE', 'review_complete': True,
        'reason': 'The AI finding has a documented human review; the system remains subject to unresolved financial and mandate checks. Committee review is required.',
        'financial_action': output['action'],
        'committee_finding': finding['finding'], 'committee_question': finding['question'],
        'reviewer_challenge': challenge.strip(), 'evidence_checked': evidence_checked.strip(),
        'reviewer_disposition': disposition.strip(),
        'warning': 'Human confirmation is not verified automatically. AI prose may still be unsupported. Never treat this as investment approval.',
    }
