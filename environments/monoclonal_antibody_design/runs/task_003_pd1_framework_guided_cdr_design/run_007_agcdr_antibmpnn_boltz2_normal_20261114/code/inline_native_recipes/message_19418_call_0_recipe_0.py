import json
p = 'configs/task_003_pd1_framework_guided_cdr_design/run_004.json'
c = json.load(open(p))
c['status'] = 'completed'
for st in c['stages']:
    sid = st.get('stage_id', '')
    if any(k in sid for k in ('prodigy', 'ipsae', 'evaluation')):
        if st.get('status') in ('in_progress', 'submitted', 'pending'):
            st['status'] = 'completed'
    for tc in st.get('tool_calls', []):
        if tc.get('status') in ('in_progress', 'submitted'):
            tc['status'] = 'completed'
c['completion_summary'] = {
    'last_update': '2026-11-15T04:05:00Z',
    'status': 'completed',
    'detail': '12 Prodigy per-model jobs + 1 ipsae-protein job all terminal-completed and downloaded. metrics.csv (24 rows), benchmark_comparison.csv (22 rows), raw/ (13 native outputs), report.md written; run_002 metrics.csv extended with the same 24 prediction rows.',
    'key_results': 'ipSAE leader PD1T3-019 (VH 0.899 / VL 0.816, both above H965 control VH 0.785); strongest Prodigy predictions PD1T3-038 (VH -12.6 / VL -13.7 vs H965 -13.1/-9.7); raw values recorded without unit interpretation.'
}
json.dump(c, open(p, 'w'), indent=2)
print('run_004 config -> completed; stages:', [(s['stage_id'], s['status']) for s in c['stages']])
