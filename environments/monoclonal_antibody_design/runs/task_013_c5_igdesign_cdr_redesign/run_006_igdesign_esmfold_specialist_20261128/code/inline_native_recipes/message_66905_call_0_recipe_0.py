import json, os
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
CFGDIR=RUN+"/configs/sampling_configs"
os.makedirs(CFGDIR, exist_ok=True)
base={
 "structure_path": RUN+"/inputs/5i5k_HLB.pdb",
 "ag_crop_json": RUN+"/inputs/ag_crop.json",
 "lmdesign_checkpoint":"/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt",
 "pmpnn_checkpoint":"/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igmpnn_acvr2b_holdout.ckpt",
 "lmdesign_num_decoding_orders":10,"lmdesign_num_pmpnn_seqs":10,"lmdesign_num_lm_seqs":1,
 "lmdesign_pmpnn_logit_temperature":0.5,"lmdesign_output_logit_temperature":0.5,
 "independent_loss":True,"condition_on_light_chain":True,"condition_on_antigen":True,
 "predict_light_chain":False,"batch_size":1,"num_batches":1,
 "epitope_idxs_or_all":"all","antigen_chain_id":"B","heavy_chain_id":"H","light_chain_id":"L",
}
regions={
 "hcdr1":{"positions":[25,26,27,28,29,30,31,32],"chain":"heavy"},
 "hcdr2":{"positions":[50,51,52,53,54,55,56,57],"chain":"heavy"},
 "hcdr3":{"positions":[96,97,98,99,100,101,102,103,104,105,106,107,108,109,110],"chain":"heavy"},
}
scopes={
 "hcdr3":{"region_order":["hcdr3"],"regions":{"hcdr3":regions["hcdr3"]}},
 "hcdr123":{"region_order":["hcdr1","hcdr2","hcdr3"],"regions":{k:regions[k] for k in ["hcdr1","hcdr2","hcdr3"]}},
}
seeds={"hcdr3_1shot":1,"hcdr3_pool":13,"hcdr123_1shot":17,"hcdr123_pool":29}
for name,seed in seeds.items():
    scope=name.rsplit("_",1)[0]; c=dict(base); c.update(scopes[scope])
    c["random_seed"]=seed
    pool = name.endswith("pool")
    c["lmdesign_num_decoding_orders"]=10 if pool else 1
    c["save_path"]=RUN+f"/runs/pools/{name}.csv"
    with open(f"{CFGDIR}/{name}.yaml","w") as f:
        import yaml; yaml.safe_dump(c,f,sort_keys=False)
    print(name, "seed",seed,"=>",c["lmdesign_num_decoding_orders"],"decoding orders x10x1 =",c["lmdesign_num_decoding_orders"]*10,"samples")
# pilot config = 1-shot hcdr3 (seed1), output to pilot dir
import shutil
shutil.copy(f"{CFGDIR}/hcdr3_1shot.yaml", f"{CFGDIR}/pilot_hcdr3_1shot.yaml")
p=f"{CFGDIR}/pilot_hcdr3_1shot.yaml"
import yaml
c=yaml.safe_load(open(p)); c["save_path"]=RUN+"/runs/pools/pilot_hcdr3_1shot.csv"
yaml.safe_dump(c,open(p,"w"),sort_keys=False)
print("pilot ready")
