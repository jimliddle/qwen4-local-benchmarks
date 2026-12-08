"""Validate this results-only export offline; never execute model output."""
import hashlib
import json
from pathlib import Path
import statistics

ROOT = Path(__file__).resolve().parent
ARMS = ('qwen38-off', 'qwen38-low', 'qwen4-off', 'qwen4-low')
DECISIONS = ('procurement', 'versions', 'rates')


def read(name):
    return json.loads((ROOT / name).read_text())


def check(records, cases, metrics, reviews):
    assert len(records) == 48, 'Expected 48 primary responses'
    assert len(cases) == 12, 'Expected 12 cases per arm'
    fixtures = {f"{c['id']}-{c['seed']}": c for c in cases}
    assert len(fixtures) == 12
    seen = set()
    calculated = {}
    for arm in ARMS:
        rows = {r['key']: r for r in metrics[arm]['rows']}
        assert set(rows) == set(fixtures)
        completed_count = 0
        decision_times = []
        decision_passes = 0
        summary_passes = 0
        arm_records = [r for r in records if r['arm'] == arm]
        assert len(arm_records) == 12
        for record in arm_records:
            key = record['key']
            assert (arm, key) not in seen, 'Duplicate response'
            seen.add((arm, key))
            case = fixtures[key]
            assert record['case'] == case['id']
            assert record['seed'] == case['seed']
            request = record['request']
            messages = request['messages']
            assert len(messages) == 2
            assert [m['role'] for m in messages] == ['system', 'user']
            assert messages[1]['content'] == case['prompt']
            assert hashlib.sha256(json.dumps(messages).encode()).hexdigest() == record['messages_sha256']
            assert request['max_tokens'] == 8192
            assert request['seed'] == case['seed']
            assert request['temperature'] == (0.0 if case['kind'] in ('math', 'tool', 'code') else 0.7)
            assert request['top_p'] == 0.8 and request['top_k'] == 20
            assert request['presence_penalty'] == 1.5
            assert request['cache_prompt'] is False
            assert request['chat_template_kwargs']['enable_thinking'] == arm.endswith('-low')
            parts = [record] + ([record['followup']] if 'followup' in record else [])
            reasoning = any(p['reasoning_received'] for p in parts)
            if arm.endswith('-off'):
                assert not reasoning
            completed = record['completed']
            final = record.get('followup', record)['final']
            if case['kind'] == 'tool':
                calls = record['tool_calls']
                valid = (len(calls) == 1 and calls[0]['function']['name'] == 'lookup_order'
                         and json.loads(calls[0]['function']['arguments']) == {'order_id': 'DEMO-731'})
                assert record['valid_tool_call'] == valid
                followup = record.get('followup', {})
                completed = bool(completed and valid and followup.get('completed')
                                 and final and not followup.get('tool_calls'))
                if followup:
                    assert json.loads(record['tool_result']) == {
                        'order_id': 'DEMO-731', 'status': 'dispatched',
                        'expected_delivery': '2026-11-14', 'delivered_at': None}
            if case['kind'] == 'math':
                assert record['expected'] == case['answer']
                substantive = record['exact_correct']
            else:
                substantive = reviews[arm][key]['substantive_pass']
            success = bool(completed and substantive)
            row = rows[key]
            assert row['completed'] == completed
            assert row['generation_completed'] == record['completed']
            assert row['successful'] == success
            assert row['substantive_pass'] == substantive
            assert row['seconds'] == record['total_elapsed_s']
            assert row['words'] == len(final.split())
            assert row['reasoning_received'] == reasoning
            completed_count += completed
            if case['id'] in DECISIONS:
                decision_times.append(record['total_elapsed_s'])
                decision_passes += success
            if case['id'] == 'summary':
                summary_passes += success
        median = statistics.median(decision_times)
        assert len(decision_times) == 6
        assert metrics[arm]['cases'] == 12
        assert metrics[arm]['completed'] == completed_count
        assert metrics[arm]['correct_complete_decisions'] == decision_passes
        assert metrics[arm]['correct_complete_summaries'] == summary_passes
        assert metrics[arm]['decision_median_s'] == median
        calculated[arm] = (decision_passes, median, completed_count)
    assert len(seen) == 48
    return calculated


def check_manifest():
    manifest = read('manifest.json')
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
              if p.is_file() and '.git' not in p.relative_to(ROOT).parts
              and '__pycache__' not in p.relative_to(ROOT).parts
              and p.name != 'manifest.json'}
    assert actual == set(manifest), 'Unexpected or missing file in export'
    for name, expected in manifest.items():
        path = ROOT / name
        assert not path.is_symlink(), 'No symlinks permitted'
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, name


def main():
    check_manifest()
    result = check(read('data/responses.json'), read('data/cases.json'),
                   read('data/metrics.json'), read('data/reviews.json'))
    for arm, (passed, median, completed) in result.items():
        print(f'{arm}: {passed}/6 decisions; {median:.1f}s median; {completed}/12 completed')
    print('PASS: 48 responses, prompt hashes, metrics and export integrity.')


if __name__ == '__main__':
    main()
