import os, json, shutil
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
CFGDIR=RUN+"/configs/sampling_configs"
os.makedirs(CFGDIR, exist_ok=True)
regions={
 "hcdr1":{"positions":[25,26,27,28,29,30,31,32],"chain":"heavy"},
 "hcdr2":{"positions":[50,51,52,53,54,55,56,57],"chain":"heavy"},
 "hcdr3":{"positions":[96,97,98,99,100,101,102,103,104,105,106,107,108,109,110],"chain":"heavy"},
}
def yaml_dump(cfg):
    lines=[]
    for k,v in cfg.items():
        if k=="regions":
            lines.append("regions:")
            for rn,r in v.items():
                lines.append(f"  {rn}:")
                lines.append(f"    positions: [{', '.join(map(str,r['positions']))}]")
                lines.append(f"    chain: \"{r['chain']}\"")
        else:
            if isinstance(v,str): lines.append(f'{k}: "{v}"')
            elif isinstance(v,bool): lines.append(f'{k}: {str(v).lower()}')
            elif isinstance(v,list): lines.append(f'{k}: [{", ".join(map(str,v))}]')
            else: lines.append(f'{k}: {v}')
    return "\n".join(lines)+"\n"
seeds={"hcdr3_1shot":1,"hcdr3_pool":13,"hcdr123_1shot":17,"hcdr123_pool":29}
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
for name,seed in seeds.items():
    scope=name.rsplit("_",1)[0]; c=dict(base)
    c["region_order"]=["hcdr3"] if scope=="hcdr3" else ["hcdr1","hcdr2","hcdr3"]
    c["regions"]={k:regions[k] for k in c["region_order"]}
    c["random_seed"]=seed
    pool=name.endswith("pool")
    c["lmdesign_num_decoding_orders"]=10 if pool else 1
    c["save_path"]=RUN+f"/runs/pools/{name}.csv"
    open(f"{CFGDIR}/{name}.yaml","w").write(yaml_dump(c))
    print(name,"seed",seed,"decoding_orders",c["lmdesign_num_decoding_orders"],"=> samples",c["lmdesign_num_decoding_orders"]*10)
    # pilot = one decoding order for hcdr3
    if name=="hcdr3_1shot":
        pc=dict(c); pc["save_path"]=RUN+"/runs/pools/pilot_hcdr3.csv"
        open(f"{CFGDIR}/pilot_hcdr3.yaml","w").write(yaml_dump(pc))
print(open(f"{CFGDIR}/hcdr3_1shot.yaml").read()[:500])
