import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()

E={}
E['s0-masked-input']={'outcome':'success','summary':'Fresh masked-input rebuild from hash-verified dataset_5bv7.pdb (bfaa5a0e): 19 H3 residues / 155 atom rows removed; gate all checks pass (zero post-mask H3 rows, remerge byte-identity, L4F/N5D at 62.17 A, chains A/B/C, flanks C104/C118)','artifacts':[
 {'path':'runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb','sha256':sha(R+'/runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb')},
 {'path':'runs/s0_masked_input/s0_gate.json','sha256':sha(R+'/runs/s0_masked_input/s0_gate.json')}],'endpoints':[]}
E['s1-adapter-split']={'outcome':'success','summary':'Masked complex split into antibody_HL_masked.pdb (C+B) and antigen_A.pdb (377 residues) in the same coordinate frame; manifest with hashes','artifacts':[
 {'path':'runs/s1_adapter/antibody_HL_masked.pdb','sha256':sha(R+'/runs/s1_adapter/antibody_HL_masked.pdb')},
 {'path':'runs/s1_adapter/antigen_A.pdb','sha256':sha(R+'/runs/s1_adapter/antigen_A.pdb')},
 {'path':'runs/s1_adapter/s1_manifest.json','sha256':sha(R+'/runs/s1_adapter/s1_manifest.json')}],'endpoints':[]}
E['s2-epitope-derivation']={'outcome':'success','summary':'Non-leaking epitope derived from the MASKED input only: 31 antigen residues with any heavy atom within 10.0 A of antibody (C+B) atoms; frozen pre-submission','artifacts':[
 {'path':'runs/s2_epitope/epitope_masked_proximity.json','sha256':sha(R+'/runs/s2_epitope/epitope_masked_proximity.json')}],'endpoints':[]}
E['s3-evalcontract-freeze']={'outcome':'success','summary':'Evaluation contract frozen before generation: 8 decisions (CAAR 6.6 A; DockQ v1-only; Track-H3 scope; plugin pin; epitope set; pool 8x32 seed 20261123; max_tokens 416 + crop rule; evaluator hashes incl. EP3b script 0ee4ec57)','artifacts':[
 {'path':'runs/s3_evalcontract/evalcontract_freeze.json','sha256':sha(R+'/runs/s3_evalcontract/evalcontract_freeze.json')}],'endpoints':[]}

for stage,evidence in E.items():
    p=R+'/execution/ev_'+stage+'.json'
    json.dump(evidence,open(p,'w'))
    r=subprocess.run(['python3',L,'--root',R,'validate','--stage',stage,'--evidence',p],capture_output=True,text=True)
    print(stage,'->',(r.stdout.strip()[:140] or r.stderr.strip()[-240:]))
