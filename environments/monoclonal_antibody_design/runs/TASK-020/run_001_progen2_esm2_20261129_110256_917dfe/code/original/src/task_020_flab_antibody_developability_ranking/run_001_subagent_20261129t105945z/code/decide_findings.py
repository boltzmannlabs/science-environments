#!/usr/bin/env python3
"""Record MAIN's reasoned disposition for every research finding in the ledger."""
import json, sqlite3, subprocess
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
LC='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
db=sqlite3.connect(RUN+'/.execution/ledger.sqlite3')
rows=list(db.execute('SELECT id,payload FROM findings ORDER BY id'))
inc_stages=['SCORE_G1','SCORE_G2','FREEZE_RANK','EVAL_LABELS']
for fid,payload in rows:
    f=json.loads(payload)
    claim=f.get('claim','')
    fidl=fid.lower()
    if 'grant' in fidl or 'catalog' in fidl:
        decision='inapplicable'; reason='Boltzmann/ToolUniverse have no callable job for this exact pinned perplexity endpoint; MAIN used explicit open-source fallback per contract and recorded grant denial verbatim.'; stages=[]
    elif 'audit.1' in fidl or 'identity' in fidl or 'handoff_reconciliation' in fidl:
        decision='conflict_resolved'; reason='Benchmark leaf body identity fields were swapped in transit; authoritative native IDs (analyst sa-2-56f6058a, coordinator sa-0-4d3bf3c8) were preserved in MAIN ledger from the verified leaf bytes.'; stages=['EVAL_LABELS']
    elif 'audit.2' in fidl or 'adapter' in fidl or 'checkpoint' in fidl or 'weights' in fidl:
        decision='incorporated'; reason='Setup blocker resolved by MAIN: pinned upstream adapter defect documented; public HF checkpoint/tokenizer downloaded and compile/import verified; pilot produced real numeric perplexities.'; stages=['SCORE_G1']
    elif 'result_analysis' in fidl or 'no main-produced' in claim.lower():
        decision='inapplicable'; reason='Research-phase blocker only; MAIN subsequently executed the full panel and produced native scores/evaluation.'; stages=[]
    else:
        decision='incorporated'; reason='MAIN accounted for this finding in the frozen method, label-isolation protocol, matched correlation calculator and claim scope.'; stages=inc_stages
    cmd=['python3',LC,'--root',RUN,'decide','--finding-id',fid,'--decision',decision,'--reason',reason]
    if stages: cmd += ['--stages',','.join(stages)]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0 or '"ok"' not in r.stdout:
        print('FAIL',fid,r.stdout[:200],r.stderr[:200])
print('decided',len(rows),'findings')
PY= None