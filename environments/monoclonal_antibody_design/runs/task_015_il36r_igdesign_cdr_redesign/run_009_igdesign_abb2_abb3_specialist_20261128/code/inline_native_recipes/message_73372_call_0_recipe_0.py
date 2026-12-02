import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(PHASE+'/research/plan_v3.json')); eps={e['id']:e for e in plan['endpoints']}
def ep(eid,v,path): return {'id':eid,'status':'computed','value':v,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
for sid,p,natv in [('V3_ABB2','results/il36r_results_v3/raw/abb2_alt_scrmsd.json',0.4611),('V3_ABB3','results/il36r_results_v3/raw/abb3_alt_scrmsd_v3.json',0.6548)]:
    ev={'outcome':'success','summary':'MANUAL REUSE of authentic predictor metrics with native-control gate PASS; ABB3 published_row metadata label corrected in v3 copy (scores/gate unchanged); original raw bytes preserved.',
      'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)}],'endpoints':[ep('E3_consistency',natv,p)]}
    open(PHASE+f'/research/ev_{sid}.json','w').write(json.dumps(ev,indent=2))
    print(sid,run(['validate','--stage',sid,'--evidence',f'research/ev_{sid}.json']))
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
p='results/il36r_results_v3'
ev={'outcome':'success','summary':'v3 five-file bundle at corrected paths; numeric E2 and errata included; original bundle and raw ABB3 JSON preserved byte-identically; lineage explicit.',
 'artifacts':[{'path':p+'/'+d,'sha256':sha(PHASE+'/'+p+'/'+d)} for d in ds]+[{'path':'research/result_manifest_v3.json','sha256':sha(PHASE+'/research/result_manifest_v3.json')}],
 'endpoints':[ep('E4_selection','22 distinct candidates + native; 3 design workflows',p+'/shortlist.csv')]}
open(PHASE+'/research/ev_V3_PACKAGE_STAGE.json','w').write(json.dumps(ev,indent=2))
print('PACKAGE',run(['validate','--stage','V3_PACKAGE_STAGE','--evidence','research/ev_V3_PACKAGE_STAGE.json']))
print('check-complete',run(['check-complete']))
