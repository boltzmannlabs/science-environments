import json, hashlib, sqlite3
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
d0=[e for e in plan['endpoints'] if e['id']=='ep_matched_scrmsd'][0]
m=json.load(open(REC+'/il17a_results/matched_scrmsd_v3.json'))
ev2={'outcome':'success','summary':'Validated ABB2 native-control measurement re-registered under versioned paths with corrected dependency input; no science regenerated.',
 'artifacts':[{'path':'il17a_results/matched_scrmsd_v3.json','sha256':sha(REC+'/il17a_results/matched_scrmsd_v3.json')},
              {'path':'il17a_results/abb2_native_control_v3.pdb','sha256':sha(REC+'/il17a_results/abb2_native_control_v3.pdb')}],
 'endpoints':[{'id':'ep_matched_scrmsd','status':'computed','definition':d0['definition'],'control_id':d0['control_id'],
               'evidence_path':'il17a_results/matched_scrmsd_v3.json','value':m['native_control_scrmsd_A']}]}
json.dump(ev2,open(REC+'/.execution/evidence_matched_v3.json','w'),indent=2)
print('written')
