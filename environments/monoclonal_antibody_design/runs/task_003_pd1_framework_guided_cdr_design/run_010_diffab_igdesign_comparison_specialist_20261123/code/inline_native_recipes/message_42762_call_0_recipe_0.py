import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/research')
for f in ['antigen_context_run004.json','tool_evidence_run004.json','benchmark_protocol_run004.json','workflow_portfolio_run004.json','phase_review_run004.json']:
    d = json.loads((root/f).read_text())
    print('==', f, '| top keys:', sorted(d.keys()))
    for k in ('status','schema_version','blockers','artifacts','findings','child_returns'):
        v = d.get(k)
        if isinstance(v, list): print('   ', k, 'len=', len(v))
        else: print('   ', k, '=', v)
    if 'findings' in d:
        for fd in d['findings'][:40]:
            print('     -', fd.get('finding_id'), '|', (fd.get('blocking') if 'blocking' in fd else ''), '|', (fd.get('description') or fd.get('summary') or '')[:110])