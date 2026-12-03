import sys, os
sys.path.insert(0, "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign")
sys.path.insert(0, "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src")
sys.path.insert(0, "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/code")
from mem_efficient_loader import load_model_mem_efficient
cfg = {
    "structure_path": "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/inputs/6hhc_seqres.pdb",
    "lmdesign_checkpoint": "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt",
    "pmpnn_checkpoint": "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igmpnn_acvr2b_holdout.ckpt",
    "save_path": "/tmp/x.csv",
    "region_order": ["hcdr3"],
    "regions": {"hcdr3": {"positions": list(range(96,109)), "chain": "heavy"}},
    "lmdesign_num_decoding_orders": 1, "lmdesign_num_pmpnn_seqs": 1, "lmdesign_num_lm_seqs": 1,
    "lmdesign_pmpnn_logit_temperature": 0.5, "lmdesign_output_logit_temperature": 0.5,
    "independent_loss": True, "condition_on_light_chain": True, "predict_light_chain": False,
    "condition_on_antigen": True, "batch_size": 1, "num_batches": 1, "random_seed": 0,
    "epitope_idxs_or_all": "all", "antigen_chain_id": "C", "heavy_chain_id": "B", "light_chain_id": "A",
}
m = load_model_mem_efficient(cfg)
print("model.device =", m.device)
for n,p in list(m.named_parameters())[:3]:
    print("  param", n, p.device, p.dtype)
print("num cuda params:", sum(1 for p in m.parameters() if p.device.type=='cuda'))
print("num cpu params:", sum(1 for p in m.parameters() if p.device.type=='cpu'))
