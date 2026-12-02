import os, shutil, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PRIOR='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_015_il36r_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# 1) Copy verified driver code (byte-identical) into this run
copies=[
 (PRIOR+'/run_001_igdesign_hcdr3_native_reconstruction/code/run_igdesign.py', ROOT+'/src/code/run_igdesign.py'),
 (PRIOR+'/run_001_igdesign_hcdr3_native_reconstruction/code/compute_aar.py', ROOT+'/src/code/compute_aar.py'),
 (PRIOR+'/run_003_antibmpnn_hcdr3_redesign/code/prep_complex_pdb.py', ROOT+'/src/code/prep_complex_pdb.py'),
]
for a,b in copies: shutil.copyfile(a,b); print('copied',os.path.basename(b),sha(b)[:12])

# 2) Build repathed IgDesign configs: only structure_path + save_path change; all scientific settings frozen identical.
CFG={
 'hcdr3_1shot': dict(region='hcdr3', orders=1, pmpnn=1, lm=1, save='hcdr3_1shot.csv'),
 'hcdr3_100':  dict(region='hcdr3', orders=10, pmpnn=10, lm=1, save='hcdr3_100.csv'),
 'hcdr123_1shot': dict(region='hcdr123', orders=1, pmpnn=1, lm=1, save='hcdr123_1shot.csv'),
 'hcdr123_100':  dict(region='hcdr123', orders=10, pmpnn=10, lm=1, save='hcdr123_100.csv'),
}
REGIONS={
 'hcdr3': 'region_order: ["hcdr3"]\nregions:\n  hcdr3:\n    positions: [96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107]\n    chain: "heavy"\n',
 'hcdr123': 'region_order: ["hcdr1", "hcdr2", "hcdr3"]\nregions:\n  hcdr1:\n    positions: [25, 26, 27, 28, 29, 30, 31, 32]\n    chain: "heavy"\n  hcdr2:\n    positions: [50, 51, 52, 53, 54, 55, 56, 57]\n    chain: "heavy"\n  hcdr3:\n    positions: [96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107]\n    chain: "heavy"\n',
}
for name,c in CFG.items():
    txt=(f'structure_path: "{ROOT}/src/inputs/6u6u.pdb"\n'
         'lmdesign_checkpoint: "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt"\n'
         'pmpnn_checkpoint: "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igmpnn_acvr2b_holdout.ckpt"\n'
         f'save_path: "{ROOT}/results/il36r_results/raw/{c["save"]}"\n\n'
         f'{REGIONS[c["region"]]}\n'
         f'lmdesign_num_decoding_orders: {c["orders"]}\n'
         f'lmdesign_num_pmpnn_seqs: {c["pmpnn"]}\n'
         f'lmdesign_num_lm_seqs: {c["lm"]}\n'
         'lmdesign_pmpnn_logit_temperature: 0.5\n'
         'lmdesign_output_logit_temperature: 0.5\n\n'
         'independent_loss: true\ncondition_on_light_chain: true\ncondition_on_antigen: true\npredict_light_chain: false\n'
         'batch_size: 1\nnum_batches: 1\nrandom_seed: 0\n\n'
         'epitope_idxs_or_all: all\nantigen_chain_id: "R"\nheavy_chain_id: "H"\nlight_chain_id: "L"\n')
    p=f'{ROOT}/src/code/{name}.yaml'; open(p,'w').write(txt)
    print('config',name,sha(p)[:12],len(txt))
