import json, sqlite3
from pathlib import Path
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
db=sqlite3.connect('.execution/ledger.sqlite3')
rows={r[0]:json.loads(r[1]) for r in db.execute("select id,spec from stages").fetchall()}
R=str(ROOT)
order=['SN0_integrity','SN1_igdesign_qualification','SN3_harness','WFA_gen','WFB_gen','EVAL_cells','REPORT_bundle']
for sid in order:
    s=json.loads(Path(f'run-artifacts/replacements/{sid}_v2.json').read_text())
    s['version']=s['version']+'+fix1-absroot'
    Path(f'run-artifacts/replacements/{sid}_v2.json').write_text(json.dumps(s))
print('versioned')
