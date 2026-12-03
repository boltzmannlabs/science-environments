import json, hashlib, subprocess, sqlite3, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; VB=PHASE+'/results/il36r_results_v3b'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(PHASE+'/research/plan_v3.json')); eps={e['id']:e for e in plan['endpoints']}
def ep(eid,v,path): return {'id':eid,'status':'computed','value':v,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
# E2 scoped replacement
s=json.loads(c.execute("select spec from stages where id='V3_E2'").fetchone()[0]); ns=dict(s); ns['id']='V3_E2_SCOPED'
ns['outputs']=[{'path':'results/il36r_results_v3b/raw/e2_aar_scoped_v2.json'}]
ns['inputs']=[{'path':'research/result_manifest_v3b.json','sha256':sha(PHASE+'/research/result_manifest_v3b.json')},
              {'path':'src/code/compute_e2_aar_scoped.py','sha256':sha(PHASE+'/src/code/compute_e2_aar_scoped.py')}]
ns['parameters']={'scope':'H3=12,H123=28','A_stratified':True,'native_not_winner':True,'no_rerun':True}
p=PHASE+'/research/replace_V3_E2_SCOPED.json'; open(p,'w').write(json.dumps(ns,indent=2))
print('replace E2',run(['replace-stage','--stage','V3_E2','--file',p,'--reason','Scope correction: per-member declared mask; versioned scoped output; prior evidence preserved; no model rerun.']))
scoped=json.load(open(VB+'/raw/e2_aar_scoped_v2.json'))
ev={'outcome':'success','summary':'Scoped numeric E2: each member scored over its declared mask (H3 12 / H123 28); protected positions excluded; A stratified; B first/best-of-24 H3-only; C parent-aware; native control separate.',
 'artifacts':[{'path':'results/il36r_results_v3b/raw/e2_aar_scoped_v2.json','sha256':sha(VB+'/raw/e2_aar_scoped_v2.json')}],
 'endpoints':[ep('E2_recovery',scoped['arms']['DESIGN_A']['HCDR3']['best']['AAR'],'results/il36r_results_v3b/raw/e2_aar_scoped_v2.json')]}
open(PHASE+'/research/ev_V3_E2_SCOPED.json','w').write(json.dumps(ev,indent=2))
print('validate E2',run(['validate','--stage','V3_E2_SCOPED','--evidence','research/ev_V3_E2_SCOPED.json']))
# package replacement
s=json.loads(c.execute("select spec from stages where id='V3_PACKAGE_STAGE'").fetchone()[0]); ns=dict(s); ns['id']='V3_PACKAGE_SCOPED'
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
ns['outputs']=[{'path':'results/il36r_results_v3b/'+d} for d in ds]
ns['inputs']=[{'path':'research/result_manifest_v3b.json','sha256':sha(PHASE+'/research/result_manifest_v3b.json')}]
ns['parameters']={'bundle':'v3b scoped E2','lineage':'prior bundles preserved'}
p=PHASE+'/research/replace_V3_PACKAGE_SCOPED.json'; open(p,'w').write(json.dumps(ns,indent=2))
print('replace PKG',run(['replace-stage','--stage','V3_PACKAGE_STAGE','--file',p,'--reason','Versioned v3b package with scoped E2; prior bundles unchanged; no science rerun.']))
ev={'outcome':'success','summary':'v3b five-file bundle with scoped E2; original and v3 bundles preserved byte-identically.',
 'artifacts':[{'path':'results/il36r_results_v3b/'+d,'sha256':sha(VB+'/'+d)} for d in ds]+[{'path':'research/result_manifest_v3b.json','sha256':sha(PHASE+'/research/result_manifest_v3b.json')}],
 'endpoints':[ep('E4_selection','22 distinct candidates + native; scoped E2',"results/il36r_results_v3b/shortlist.csv")]}
open(PHASE+'/research/ev_V3_PACKAGE_SCOPED.json','w').write(json.dumps(ev,indent=2))
print('validate PKG',run(['validate','--stage','V3_PACKAGE_SCOPED','--evidence','research/ev_V3_PACKAGE_SCOPED.json']))
print('check-complete',run(['check-complete']))
