# v3 configs -> v3 outputs; and build replacement stages WFA/WFB v3 (no inner flock, v3 outputs)
import json, sqlite3, yaml, hashlib
from pathlib import Path
ROOT=Path('.')
REPO='/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign'
RAW=ROOT/'acvr2b_results/raw'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# configs
for scope,ro in (('hcdr3',['hcdr3']),('hcdr123',['hcdr1','hcdr2','hcdr3'])):
    for tag,knobs in (('1shot',dict(lmdesign_num_decoding_orders=1,lmdesign_num_pmpnn_seqs=1,lmdesign_num_lm_seqs=1)),
                      ('100',dict(lmdesign_num_decoding_orders=10,lmdesign_num_pmpnn_seqs=10,lmdesign_num_lm_seqs=1))):
        src=ROOT/f'code/{scope}_{tag}_v2.yaml'
        c=yaml.safe_load(src.read_text())
        c['save_path']=str(RAW/f'{scope}_igdesign_{tag}_v3.csv')
        (ROOT/f'code/{scope}_{tag}_v3.yaml').write_text(yaml.safe_dump(c,sort_keys=False))
print('v3 configs written')
db=sqlite3.connect('.execution/ledger.sqlite3')
rows={r[0]:json.loads(r[1]) for r in db.execute("select id,spec from stages").fetchall()}
for sid,script in (('WFA_gen_v2','code/run_wfa_v3.sh'),('WFB_gen_v2','code/run_wfb_v3.sh')):
    s=dict(rows[sid]); s['id']=sid.replace('_v2','_v3'); s['version']=s['version']+'+fix2-no-inner-flock'
    s['command']=['bash','-lc',f'cd /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign && bash {script}']
    s['outputs']=[{'path':o['path'].replace('_v2','_v3'),'role':o['role']} for o in s['outputs']]
    Path(f'run-artifacts/replacements/{s["id"]}.json').write_text(json.dumps(s))
    print(s['id'],'outputs',[o['path'] for o in s['outputs']])
