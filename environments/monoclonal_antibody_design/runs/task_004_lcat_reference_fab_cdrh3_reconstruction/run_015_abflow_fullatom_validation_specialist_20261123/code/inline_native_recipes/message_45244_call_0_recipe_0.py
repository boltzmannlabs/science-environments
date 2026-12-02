import json, hashlib, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
os.makedirs(NEW+'/runs/s0_reuse',exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
S0_PDB=OLD+'/runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'
S0_GATE=OLD+'/runs/s0_masked_input/s0_gate.json'
S1_AB=OLD+'/runs/s1_adapter/antibody_HL_masked.pdb'
S1_AG=OLD+'/runs/s1_adapter/antigen_A.pdb'
expect={'masked':('cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1'),
        'ab':('1a1b79dd0908387224b89f29b9f4b3406db3899bc14132e73c524f3cda3c17e6'),
        'ag':('d532ebca25dd17aee1a999ab1c94911e8cce8fa2b39c3fa679c9d64370f0f511')}
actual={'masked':sha(S0_PDB),'ab':sha(S1_AB),'ag':sha(S1_AG),'gate':sha(S0_GATE)}
ok=(actual['masked']==expect['masked'][0] and actual['ab']==expect['ab'][0] and actual['ag']==expect['ag'][0])
man={'stage':'s0-reuse-gate','verified_utc':'2026-11-24T10:2x:00Z',
 'reused_outputs':[
  {'role':'masked_complex','path':S0_PDB,'sha256':actual['masked'],'expected':expect['masked'][0],'match':actual['masked']==expect['masked'][0]},
  {'role':'s0_gate','path':S0_GATE,'sha256':actual['gate']},
  {'role':'antibody_HL_masked','path':S1_AB,'sha256':actual['ab'],'expected':expect['ab'][0],'match':actual['ab']==expect['ab'][0]},
  {'role':'antigen_A','path':S1_AG,'sha256':actual['ag'],'expected':expect['ag'][0],'match':actual['ag']==expect['ag'][0]}],
 'source_dataset':{'path':'/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb','sha256':'bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783'},
 'verdict':'PASS' if ok else 'FAIL'}
json.dump(man,open(NEW+'/runs/s0_reuse/reuse_manifest.json','w'),indent=1)
print(json.dumps(man,indent=1)[:900])
