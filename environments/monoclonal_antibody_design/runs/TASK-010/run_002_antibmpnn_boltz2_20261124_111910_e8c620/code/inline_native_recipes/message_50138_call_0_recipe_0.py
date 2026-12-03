import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={"artifacts":[
 {"path":R+"/prep/mapping_tables.json","role":"maps","sha256":sha(R+"/prep/mapping_tables.json")},
 {"path":R+"/prep/native_reference_evaluator_custody.pt","role":"native_ref","sha256":sha(R+"/prep/native_reference_evaluator_custody.pt")}],
 "checks":{"n_targets":75,"pdb_matched":75,"h3_len_range":[4,23],"custody":"evaluator-only"},
 "outcome":"success",
 "summary":"Mapping tables built for all 75 Tier A complexes: chain roles, IMGT/Chothia H3 indices, sequences, PDB paths matched for 75/75; native CDR-H3 seq+coords stored in evaluator-custody file excluded from design stages"}
json.dump(ev,open(R+'/prep/p2_evidence.json','w'),indent=2); print('ok')
