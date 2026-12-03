import json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
os.makedirs(R+'/execution',exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

rep={
 'id':'s4-epitope-abgen-v2',
 'workflow':'wf-a-run005',
 'operation':'epitope-conditioned CDR-H3 backbone regeneration (remote Boltzmann job epitope_abgen, PDB mode) — replacement for failed s4-epitope-abgen with gly-bridge placeholder input',
 'tool':'boltzmann_submit',
 'version':'plugin pin 5e04752af021f2a7/env 0e455678de25453da64d919392205c35; module sha 753ca5a4...',
 'inputs':[
   {'from_stage':'s1-adapter-split','path':'runs/s1_adapter/antibody_HL_masked.pdb'},
   {'from_stage':'s1-adapter-split','path':'runs/s1_adapter/antigen_A.pdb'},
   {'from_stage':'s2-epitope-derivation','path':'runs/s2_epitope/epitope_masked_proximity.json'},
   {'path':R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge_v6.pdb','sha256':sha(R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge_v6.pdb')}],
 'parameters':{
   'job_name':'epitope_abgen',
   'experiment_data':{
     'mask_cdrs':'hcdr3','heavy_chain_id':'C','light_chain_id':'B','antigen_chain_ids':['A'],
     'epitope_residues':'31 residues A:39-A:74,A:115,A:117 (non-leaking masked-proximity derivation, frozen in s2 artifact)',
     'samples_per_task':8,'seed':20261123,'max_tokens':416},
   'submission_policy':'single qualified submission; poll same doc_id; record-job immediately',
   'input_repair_diagnosis':'attempt 1 (job 6b044b2f8e07760a3d1b018f) failed terminally at remote preprocessing: service numbers+masks the CDR itself, so a physically-deleted H3 gives "no masked regions resolved". Repair: 19-residue poly-GLY placeholder loop (v6: Hermite trace with anchor-derived tangents + repair relaxation + sequential bond projection), independently verified 0 full-atom nonbonded clashes, 12.42 A antigen clearance, exact 3.8 A chain geometry, framework byte-identical, no native-H3 information (poly-glycine sequence, synthetic coordinates from masked-input geometry only).'},
 'seed':20261123,
 'depends_on':['s1-adapter-split','s2-epitope-derivation','s3-evalcontract-freeze'],
 'outputs':[
   {'path':'runs/s4_abgen/out_v2/'},
   {'path':'runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge_v6.pdb'},
   {'path':'runs/s4_abgen/attempt2_input/bridge_v6_independent_verification.json'}],
 'required_endpoints':[],
 'kind':'remote'}
json.dump(rep,open(R+'/execution/replacement_s4.json','w'),indent=1)
print('replacement written')
