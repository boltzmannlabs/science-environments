# Validate r-s4 with explicit UNAVAILABLE endpoints (status negative with reasons where no valid structure).
import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(R+'/execution/plan.json'))
defs={e['id']:e for e in plan['endpoints']}
def ep(i,status,val,reason=None):
    d={'id':i,'status':status,'definition':defs[i]['definition'],'control_id':defs[i]['control_id'],'evidence_path':'runs/s9_eval/metrics.json'}
    if val is not None: d['value']=val
    if reason: d['reason']=reason
    return d
un='no valid candidate-specific full-atom structure (identity gate excluded all 32 injected folds and the co-design output on geometric-collapse grounds); value not zeroed'
ev={'outcome':'success',
 'summary':'Sequence endpoints computed for the 32 FROZEN candidates (AAR mean 0.2665, CAAR 0.1667 @6.6 A / 12 contacts); all structural/interface endpoints recorded UNAVAILABLE with explicit geometric-failure reasons; definitions frozen PRE-outcome in runs/s9_eval/endpoint_definitions.json.',
 'artifacts':[{'path':'runs/s9_eval/metrics.json','sha256':sha(R+'/runs/s9_eval/metrics.json')},
              {'path':'runs/s9_eval/endpoint_definitions.json','sha256':sha(R+'/runs/s9_eval/endpoint_definitions.json')}],
 'endpoints':[
  ep('EP1_AAR','computed',0.2665), ep('EP2_CAAR','computed',0.1667),
  ep('EP3a','negative',None,un), ep('EP3b','negative',None,un), ep('EP3c','negative',None,un),
  ep('EP4_TM','negative',None,un), ep('EP5_allatom','negative',None,un),
  ep('EP6_DockQ','negative',None,un+'; DockQ v2 not installed'),
  ep('EP7_contacts_clashes','negative',None,un),
  ep('EP8_constraint','computed',0),
  ep('EP9_integrity','computed',1)]}
json.dump(ev,open(R+'/execution/ev_s4.json','w'))
r=subprocess.run(['python3',L,'--root',R,'validate','--stage','r-s4-endpoints','--evidence',R+'/execution/ev_s4.json'],capture_output=True,text=True)
print('r-s4:',r.stdout.strip() or r.stderr.strip()[-400:])
