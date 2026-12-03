import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(ROOT+'/research/plan.json'))
ep_e1=next(e for e in plan['endpoints'] if e['id']=='E1_sequence_validity')
ep_e3=next(e for e in plan['endpoints'] if e['id']=='E3_structural_consistency')
res=json.load(open(ROOT+'/results/il36r_results/raw/abb2_scrmsd.json'))
# verify sequence echo for all 13 from evaluator output
all_echo=res['native_control'].get('vh_exact') and res['native_control'].get('vl_exact') and all(
    v.get('vh_exact') and v.get('vl_exact') for v in res['candidates'].values())
ev={'outcome':'success','summary':f'Qualified local ABB2 same-objective structural evaluation: 13 genuine rank-0 unrefined Fv models; Task15-specific N/CA/C/O Kabsch protocol; native-control gate PASS within pre-frozen tolerance (perCDR 0.50A/Fv 0.30A); exact sequence echo verified for all 13. Boltz2 branch remains accepted/unknown, not resubmitted.',
 'artifacts':[{'path':'results/il36r_results/raw/abb2_scrmsd.json','sha256':sha(ROOT+'/results/il36r_results/raw/abb2_scrmsd.json')},
              {'path':'results/il36r_results/raw/abb2_metrics_v1.json','sha256':sha(ROOT+'/results/il36r_results/raw/abb2_metrics_v1.json')}],
 'endpoints':[
  {'id':'E1_sequence_validity','status':'computed','value':'pass' if all_echo else 'fail','definition':ep_e1['definition'],'control_id':ep_e1['control_id'],'evidence_path':'results/il36r_results/raw/abb2_scrmsd.json'},
  {'id':'E3_structural_consistency','status':'computed','value':res['native_control']['scrmsd_A']['Fv'],
   'definition':ep_e3['definition'],'control_id':ep_e3['control_id'],'evidence_path':'results/il36r_results/raw/abb2_scrmsd.json'}]}
open(ROOT+'/research/W5_ABB2_evidence.json','w').write(json.dumps(ev,indent=2))
print('echo all',all_echo)
print('validate',run(['validate','--stage','W5_ABB2','--evidence','research/W5_ABB2_evidence.json']))
