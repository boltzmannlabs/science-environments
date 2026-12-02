# Build replacement stage files with real absolute paths (new IDs, same operation/deps/outputs/roles)
import json, hashlib, sqlite3
from pathlib import Path
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
db=sqlite3.connect('.execution/ledger.sqlite3')
rows={r[0]:json.loads(r[1]) for r in db.execute("select id,spec from stages").fetchall()}
IG_REPO='/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign'
IG_ENV='/home/boltzmann10/anaconda3/envs/igdesign/bin/python'
GPU_LOCK='/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock'
R=str(ROOT)
repl={}
def fix(s):
    s=dict(s); s['id']=s['id']+'_v2'
    for a in s.get('inputs',[]):
        if not a.get('from_stage'):
            p=Path(a['path']); a['path']=str(p) if p.is_absolute() else str(ROOT/p)
    s['cwd']=R
    c=s.get('command')
    if c:
        s['command']=[x.replace('{root}',R) for x in c]
    # remap deps on replaced stages
    s['depends_on']=[ (d+'_v2' if d in repl else d) for d in s['depends_on']]
    for a in s.get('inputs',[]):
        if a.get('from_stage') and a['from_stage'] in repl: a['from_stage']=a['from_stage']+'_v2'
    return s
# order matters: define replacements in dependency order
order=['SN0_integrity','SN1_igdesign_qualification','SN3_harness','WFA_gen','WFB_gen','EVAL_cells','REPORT_bundle']
out={}
for sid in order:
    s=fix(rows[sid]); repl[sid]=s['id']; out[sid]=s
Path('run-artifacts/replacements').mkdir(parents=True,exist_ok=True)
for sid,s in out.items():
    Path(f'run-artifacts/replacements/{sid}_v2.json').write_text(json.dumps(s))
print('written:',[s['id'] for s in out.values()])
