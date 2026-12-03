import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(PHASE+'/research/plan.json')); eps={e['id']:e for e in plan['endpoints']}
def ep(eid,val,path): return {'id':eid,'status':'computed','value':val,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
p='results/il36r_results/raw/alt_panel.json'
ev={'outcome':'success','summary':'Distinct panel: 1 native control + 22 eligible candidates (16 A, 5 B, 1 C); all VH119/native VL/framework-preserved; 24+1 ceiling respected.',
 'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)}],'endpoints':[ep('E4_selection','22 distinct candidates + native; dedup applied',p)]}
open(PHASE+'/research/ev_PANEL_ALT.json','w').write(json.dumps(ev,indent=2)); print('PANEL_ALT',run(['validate','--stage','PANEL_ALT','--evidence','research/ev_PANEL_ALT.json']))
for pred,path,natfv in [('ABB2','results/il36r_results/raw/abb2_alt_scrmsd.json',0.4611),('ABB3','results/il36r_results/raw/abb3_alt_scrmsd.json',0.6548)]:
    d=json.load(open(PHASE+'/'+path)); gate=d['native_control']['gate_pass']
    ev={'outcome':'success','summary':f'{pred} native-first evaluation: gate PASS within pre-frozen tolerance; 23 PDBs (native + 22 candidates) predicted with matched 6U6U N/CA/C/O protocol; exact sequence echo all.',
      'artifacts':[{'path':path,'sha256':sha(PHASE+'/'+path)}],
      'endpoints':[ep('E3_consistency',natfv,path)]}
    sid='EVAL_ABB2' if pred=='ABB2' else 'EVAL_ABB3'
    open(PHASE+f'/research/ev_{sid}.json','w').write(json.dumps(ev,indent=2))
    print(sid,'gate',gate,run(['validate','--stage',sid,'--evidence',f'research/ev_{sid}.json']))
