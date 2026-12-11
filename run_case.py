"""Single authorized cash-floor sensitivity; never edits canonical baseline."""
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from corporate import analysis as corp
from integrated import evaluate, gate

DEST = Path(__file__).resolve().parent
start = datetime.now(timezone.utc).isoformat(timespec='seconds')
commit = '572f8b9291d8210bca72e068377734288f9297c2'
commit_time = datetime.fromisoformat('2026-12-07T22:25:52+00:00')
if datetime.fromisoformat(start) <= commit_time:
    raise RuntimeError('Run must follow the verified prediction commit.')
base_path = ROOT / 'corporate/data/assumptions/approved.json'
base_output_path = ROOT / 'visible_output.json'
expected = {'assumptions': '1bbeb5031a0a02c0ccfbf432a3fb21236ccf734cf7d1d4fe9b9f8de626478b38', 'output': '72a2d4eded0c5761a1b5a3e1cef4a0775393b822940917e0c51128b27e6a129a'}
hash_file = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
if hash_file(base_path) != expected['assumptions'] or hash_file(base_output_path) != expected['output']:
    raise RuntimeError('Baseline differs from the preserved snapshot.')
baseline = evaluate()
if not baseline['reviewed_input_hashes_match']:
    raise RuntimeError('Baseline source and model provenance guard failed.')
assumptions = json.loads(base_path.read_text())
changed = copy.deepcopy(assumptions)
assert changed['financing_policy']['minimum_cash'] == 1000.0
changed['financing_policy']['minimum_cash'] = 1500.0
comparison = copy.deepcopy(changed)
comparison['financing_policy']['minimum_cash'] = 1000.0
assert comparison == assumptions, 'More than the authorized input differs.'
historical = json.loads((ROOT/'corporate/data/historical/verified.json').read_text())
results = {}
for label, config in [('baseline', assumptions), ('changed', changed)]:
    scenarios = {}
    for case in ('base', 'low'):
        case_config = corp._apply_overrides(config, config['decision_analysis']['cases'][case].get('overrides', {}))
        model = corp.run_analysis(historical, case_config, _include_decision_analysis=False)
        scenarios[case] = [{'year': y['year'], 'cash': y['balance_sheet']['cash'], 'minimum': y['financing_policy']['minimum_cash'], 'met': y['financing_policy']['minimum_cash_requirement_met'], 'draw': y['financing_policy']['revolver_draw'], 'cumulative_draw': y['financing_policy']['revolver_draw_balance'], 'financing_interest': y['income_statement']['financing_policy_interest']} for y in model['forecast_years']]
    # Provenance refers to unchanged reviewed sources and model, plus this explicitly
    # identified student-selected sensitivity. It does not assert the new floor is
    # an approved company policy or modify the baseline snapshot/hash guard.
    assessment = gate(scenarios, {'available_at_cutoff': True, 'relevant': True, 'consistent': True, 'reconciled': True})
    checks = baseline['proposal']['mandate_checks']
    stop = assessment['blocks_proposal'] or any(x['status'] != 'PASS' for x in checks.values())
    results[label] = {'scenarios': scenarios, 'corporate_gate': assessment,
                      'proposed_action': 'BLOCK / DEFER PROPOSED ALLOCATION' if stop else 'ELIGIBLE FOR FURTHER HUMAN REVIEW',
                      'proposal_mandate_checks': checks,
                      'system_decision': baseline['system_decision']}
if hash_file(base_path) != expected['assumptions'] or hash_file(base_output_path) != expected['output']:
    raise RuntimeError('Canonical baseline changed during the run.')
(DEST/'assumptions.json').write_text(json.dumps(changed, indent=2, ensure_ascii=False)+'\n')
result = {'commit': commit, 'commit_time_utc': commit_time.isoformat(), 'run_start_utc': start,
          'run_end_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
          'single_change': {'path': 'financing_policy.minimum_cash', 'old_usd_m': 1000, 'new_usd_m': 1500},
          'provenance': 'Student-selected sensitivity, not approved company policy; baseline source/model hash guard checked; no canonical reviewed hash or source was changed.',
          'baseline': results['baseline'], 'changed': results['changed'], 'baseline_sha256': expected}
(DEST/'comparison.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
print('Case run complete at', result['run_end_utc'], 'UTC; gate', results['changed']['corporate_gate']['status'], 'action', results['changed']['proposed_action'])
