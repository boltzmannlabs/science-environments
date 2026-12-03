import json, hashlib, sqlite3
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Packaging stage has no endpoints; artifacts must cover its output and can include all deliverables
deliv=['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md',
       'scope_erratum_v1.md','context_only_values_v1.json','il17a_target_blocker_v1.md',
       'predictor_qualification_v1.json','abb2_native_control.pdb','matched_scrmsd_v1.json',
       'sequences.fasta','candidates.csv','reused_artifact_scopes.json','deliverable_manifest_v2.json']
ev={'outcome':'success','summary':'Versioned recovery bundle assembled from validated prior artifacts (reused by hash) and new recovery measurements with explicit IL-17F/antigen-free scope labels. No new design science generated.',
 'artifacts':[{'path':'il17a_results/'+f,'sha256':sha(REC+'/il17a_results/'+f)} for f in deliv],
 'endpoints':[]}
json.dump(ev,open(REC+'/.execution/evidence_package_v2.json','w'),indent=2)
# matched v2 evidence
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
d0=[e for e in plan['endpoints'] if e['id']=='ep_matched_scrmsd'][0]
m=json.load(open(REC+'/il17a_results/matched_scrmsd_v2.json'))
ev2={'outcome':'success','summary':'Re-registered validated ABB2 native-control measurement bytes under versioned paths after packaging stage replacement; no science regenerated.',
 'artifacts':[{'path':'il17a_results/matched_scrmsd_v2.json','sha256':sha(REC+'/il17a_results/matched_scrmsd_v2.json')},
              {'path':'il17a_results/abb2_native_control_v2.pdb','sha256':sha(REC+'/il17a_results/abb2_native_control_v2.pdb')}],
 'endpoints':[{'id':'ep_matched_scrmsd','status':'computed','definition':d0['definition'],'control_id':d0['control_id'],
               'evidence_path':'il17a_results/matched_scrmsd_v2.json','value':m['native_control_scrmsd_A']}]}
json.dump(ev2,open(REC+'/.execution/evidence_matched_v2.json','w'),indent=2)
print('evidences written')
