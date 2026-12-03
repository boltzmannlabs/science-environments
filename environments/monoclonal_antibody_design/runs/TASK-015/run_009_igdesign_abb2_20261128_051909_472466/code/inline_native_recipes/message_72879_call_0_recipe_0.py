import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# dataset index mapping: IgDesign crops antigen; epitope indices are 0-based positions in the cropped chain.
# Use author numbering minus construct start (21) for a first-pass interface mask; record the mapping basis explicitly.
iface=json.load(open(PHASE+'/src/inputs/il36r_interface.json'))['interface_residues_R_author']
# author residues 21..217 -> dataset 0-based index = author-21
epi=[r-21 for r in iface]
cfg={'structure_path':PHASE+'/src/inputs/6u6u.pdb',
 'lmdesign_checkpoint':'/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt',
 'pmpnn_checkpoint':'/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igmpnn_acvr2b_holdout.ckpt',
 'save_path':PHASE+'/results/il36r_results/raw/design_b_samples.csv',
 'region_order':['hcdr3'],
 'lmdesign_num_decoding_orders':4,'lmdesign_num_pmpnn_seqs':6,'lmdesign_num_lm_seqs':1,
 'lmdesign_pmpnn_logit_temperature':0.8,'lmdesign_output_logit_temperature':0.8,
 'independent_loss':True,'condition_on_light_chain':True,'condition_on_antigen':True,'predict_light_chain':False,
 'batch_size':1,'num_batches':1,'random_seed':101,
 'epitope_idxs_or_all':epi,'antigen_chain_id':'R','heavy_chain_id':'H','light_chain_id':'L',
 'regions':{'hcdr3':{'positions':[96,97,98,99,100,101,102,103,104,105,106,107],'chain':'heavy'}}}
p=PHASE+'/configs/design_b.yaml'; open(p,'w').write(json.dumps(cfg,indent=2)+'\n')
print('config',p,'sha',sha(p)[:12],'epitope idxs',epi,'budget 4x6x1=24 draws')
