import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# Evidence for s0..s3 (all completed pre-import; manual stages)
def ev(stage,summary,artifacts):
    return {'outcome':'success','summary':summary,'artifacts':[{'path':a,'sha256':sha(R+'/'+a)} for a in artifacts],'endpoints':[]}

E={}
E['s0-masked-input']=ev('s0','Fresh masked-input rebuild from hash-verified dataset_5bv7.pdb (bfaa5a0e): 19 H3 residues/155 atom rows removed; gate all checks pass (zero post-mask H3 rows, remerge byte-identity, L4F/N5D at 62.17 A, chains A/B/C, flanks C104/C118)', 
  ['runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb','runs/s0_masked_input/s0_gate.json'])
E['s1-adapter-split']=ev('s1','Masked complex split into antibody_HL_masked.pdb (C+B, 1650 atoms) and antigen_A.pdb (377 res, 3036 atoms) in the same frame; manifest with hashes','runs/s1_adapter/s1_manifest.json')
# note: outputs must all have evidence artifacts; s1 outputs include the two pdbs
E['s1-adapter-split']['artifacts']=[{'path':'runs/s1_adapter/antibody_HL_masked.pdb','sha256':sha(R+'/runs/s1_adapter/antibody_HL_masked.pdb')},
 {'path':'runs/s1_adapter/antigen_A.pdb','sha256':sha(R+'/runs/s1_adapter/antigen_A.pdb')},
 {'path':'runs/s1_adapter/s1_manifest.json','sha256':sha(R+'/runs/s1_adapter/s1_manifest.json')}]
E['s2-epitope-derivation']=ev('s2','Non-leaking epitope derived from masked input only: 31 antigen residues with heavy atom within 10.0 A of antibody atoms; frozen pre-submission','runs/s2_epitope/epitope_masked_proximity.json')
E['s3-evalcontract-freeze']=ev('s3','Evaluation contract frozen: 8 decisions incl. CAAR 6.6 A, DockQ v1-only, Track-H3 scope, plugin pin, epitope set, pool/seed, max_tokens+crop rule, evaluator hashes (EP3b script 0ee4ec57...)','runs/s3_evalcontract/evalcontract_freeze.json')

for stage,evidence in E.items():
    p=f'/tmp/ev_{stage}.json'
    json.dump(evidence,open(p,'w'))
    r=subprocess.run(['python3',L,'--root',R,'validate','--stage',stage,'--evidence',p],capture_output=True,text=True)
    print(stage, r.stdout.strip()[:120] or r.stderr.strip()[-200:])
