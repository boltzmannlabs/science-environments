import json, sqlite3
from pathlib import Path
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
db=sqlite3.connect('.execution/ledger.sqlite3')
rows={r[0]:json.loads(r[1]) for r in db.execute("select id,spec from stages").fetchall()}
R=str(ROOT)
order=['SN0_integrity','SN1_igdesign_qualification','SN3_harness','WFA_gen','WFB_gen','EVAL_cells','REPORT_bundle']
def fix(s):
    s=dict(s); s['id']=s['id']+'_v2'; s['cwd']=R
    for a in s.get('inputs',[]):
        if not a.get('from_stage'):
            p=Path(a['path']); a['path']=str(p) if p.is_absolute() else str(ROOT/p)
    c=s.get('command')
    if c: s['command']=[x.replace('{root}',R) for x in c]
    # deps and from_stage stay EXACTLY as the original (superseded ids resolve via runtime)
    # outputs: distinct versioned paths, same roles/order
    outs=[]
    for o in s['outputs']:
        o=dict(o); p=Path(o['path'])
        o['path']=str(p.parent/ (p.name.rsplit('.',1)[0] + '_v2.' + p.name.rsplit('.',1)[1] if '.' in p.name else p.name+'_v2'))
        outs.append(o)
    s['outputs']=outs
    return s
for sid in order:
    s=fix(rows[sid])
    Path(f'run-artifacts/replacements/{sid}_v2.json').write_text(json.dumps(s))
    print(s['id'],'-> outputs',[o['path'] for o in s['outputs']],'deps',s['depends_on'])
