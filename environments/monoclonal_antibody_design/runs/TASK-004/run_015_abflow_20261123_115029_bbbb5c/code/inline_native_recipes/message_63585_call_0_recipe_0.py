import json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# WF4-B co-design input: the SAME bridge complex used for injection (GLY bridge, masked-only), named 5bv7_codesign.pdb
p=OLD+'/runs/s7_csp/input/5bv7.pdb'  # bridge complex with 5bv7 key
import shutil, os
os.makedirs(R+'/runs/s10_codesign/input',exist_ok=True)
dst=R+'/runs/s10_codesign/input/5bv7.pdb'
shutil.copyfile(p,dst)
ts=R+'/runs/s10_codesign/input/codesign_test_set.jsonl'
with open(ts,'w') as f:
    f.write(json.dumps({'pdb_data_path':dst,'heavy_chain':'C','light_chain':'B','antigen_chains':['A']})+'\n')
q={'route':'WF4-B (AbFlow co-design on leakage-free GLY-bridge complex)',
 'trigger':'r-s3-identity NEGATIVE: all 32 CSP struct-only injected folds have collapsed H3 (7 bonds<2.5A each) — recorded in runs/s8_fullatom_candidates/identity_gate.json',
 'distinctness':'run_001 used native-derived dataset input with paratope_centric ckpt; this arm conditions co-design on the verified non-native poly-GLY bridge complex (597fe83c lineage), producing NEW H3 sequence+structure — different conditioning hypothesis, not a seed/rename',
 'checkpoint':'paratope_centric_design.ckpt sha fcc614dc..., AbFlowModel struct_only=False paratope=H3 cdr_type=[H3] (verified this turn)',
 'no_leak':'input = bridge complex (GLY H3, no native H3 sequence/coordinates/pose); no --pep_file; antigen surface disclosed as reference-derived antigen-side conditioning',
 'input_sha':sha(dst),'test_set':ts,
 'plan':'ONE GPU stage co-design (n samples pooled), freeze candidates BEFORE native unseal, then EP1-EP9 with declared definitions; co-design outputs full-atom candidates'}
json.dump(q,open(R+'/runs/s10_codesign/route_qualification.json','w'),indent=1)
print('WF4-B qualified; input sha:',sha(dst))
