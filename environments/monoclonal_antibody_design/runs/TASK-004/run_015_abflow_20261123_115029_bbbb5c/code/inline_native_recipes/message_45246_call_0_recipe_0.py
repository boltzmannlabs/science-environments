# fix the mangled expected-dict (tuple typo) and rewrite the manifest correctly
import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
paths={'masked_complex':OLD+'/runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb',
       's0_gate':OLD+'/runs/s0_masked_input/s0_gate.json',
       'antibody_HL_masked':OLD+'/runs/s1_adapter/antibody_HL_masked.pdb',
       'antigen_A':OLD+'/runs/s1_adapter/antigen_A.pdb'}
expected={'masked_complex':'cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1',
          'antibody_HL_masked':'1a1b79dd0908387224b89f29b9f4b3406db3899bc14132e73c524f3cda3c17e6',
          'antigen_A':'d532ebca25dd17aee1a999ab1c94911e8cce8fa2b39c3fa679c9d64370f0f511'}
entries=[]
allok=True
for role,p in paths.items():
    h=sha(p)
    exp=expected.get(role)
    match=(exp is None) or (h==exp)
    if exp and not match: allok=False
    entries.append({'role':role,'path':p,'sha256':h,'expected':exp,'match':match})
man={'stage':'s0-reuse-gate','verified_utc':'2026-11-24T10:25:00Z','reused_outputs':entries,
 'source_dataset':{'path':'/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb','sha256':'bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783'},
 'verdict':'PASS' if allok else 'FAIL'}
json.dump(man,open(NEW+'/runs/s0_reuse/reuse_manifest.json','w'),indent=1)
print('verdict:',man['verdict'])
for e in entries: print(e['role'],e['sha256'][:16],'match:',e['match'])
