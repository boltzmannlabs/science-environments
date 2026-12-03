import json, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for ep,files,summary in [
 ('ep_source_identity',['il17a_results/scope_erratum_v1.md','il17a_results/context_only_values_v1.json'],'Primary-source identity gate and context-only released values verified; no model inference; 20/20 CSV transcription exact.'),
 ('ep_target_blocker',['il17a_results/il17a_target_blocker_v1.md'],'Exact experimental IL-17A+Afasevikumab complex absent; fail-closed blocker recorded with source evidence.'),
]:
    arts=[{'path':f,'sha256':sha(REC+'/'+f)} for f in files]
    ev={'outcome':'success','summary':summary,'artifacts':arts,
        'endpoints':[{'id':ep,'status':'computed' if ep!='ep_target_blocker' else 'negative',
          'definition':{'ep_source_identity':'CSV IL17A is assay label; 6PPG F/G = IL-17F; no experimental IL-17A+Afasevikumab complex; released values context-only.',
                        'ep_target_blocker':'Exact IL-17A experimental complex absent; fail-closed; no target substitution.'}[ep],
          'control_id':{'ep_source_identity':'ctl_6ppg_native','ep_target_blocker':'ctl_input_gate'}[ep],
          'evidence_path':files[0],
          **({'value':{'csv_transcription':'20/20 at 4dp','source_only':True}} if ep=='ep_source_identity' else {'reason':'No authoritative experimental IL-17A+afasevikumab VH/VL complex with chain IDs, residue map, construct boundaries and isoform in declared inputs or pinned primary sources as of 2026-11-26.', 'value':None})}]}
    fn=REC+'/.execution/evidence_'+ep+'.json'
    json.dump(ev,open(fn,'w'),indent=2)
    print(ep,'->',fn)
