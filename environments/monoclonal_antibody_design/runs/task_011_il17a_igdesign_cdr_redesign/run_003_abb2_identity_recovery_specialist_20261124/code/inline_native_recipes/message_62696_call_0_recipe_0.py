import json, sqlite3, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
defs={e['id']:e['definition'] for e in plan['endpoints']}
evs={
 'ep_source_identity':{
  'outcome':'success','summary':'Primary-source identity gate and context-only released values verified; no model inference; 20/20 CSV transcription exact.',
  'artifacts':[{'path':'il17a_results/scope_erratum_v1.md','sha256':sha(REC+'/il17a_results/scope_erratum_v1.md')},
               {'path':'il17a_results/context_only_values_v1.json','sha256':sha(REC+'/il17a_results/context_only_values_v1.json')}],
  'endpoints':[{'id':'ep_source_identity','status':'computed','definition':defs['ep_source_identity'],'control_id':'ctl_6ppg_native',
                'evidence_path':'il17a_results/scope_erratum_v1.md','value':{'csv_transcription':'20/20 at 4dp','source_only':True}}]},
 'ep_target_blocker':{
  'outcome':'negative','summary':'Exact experimental IL-17A+Afasevikumab complex absent; fail-closed blocker recorded with source evidence.',
  'artifacts':[{'path':'il17a_results/il17a_target_blocker_v1.md','sha256':sha(REC+'/il17a_results/il17a_target_blocker_v1.md')}],
  'endpoints':[{'id':'ep_target_blocker','status':'negative','definition':defs['ep_target_blocker'],'control_id':'ctl_input_gate',
                'evidence_path':'il17a_results/il17a_target_blocker_v1.md',
                'reason':'No authoritative experimental IL-17A+afasevikumab VH/VL complex with chain IDs, residue map, construct boundaries and isoform in declared inputs or pinned primary sources as of 2026-11-26.'}]}
}
for ep,ev in evs.items():
    json.dump(ev,open(REC+'/.execution/evidence_'+ep+'.json','w'),indent=2)
    print('rewrote',ep)
