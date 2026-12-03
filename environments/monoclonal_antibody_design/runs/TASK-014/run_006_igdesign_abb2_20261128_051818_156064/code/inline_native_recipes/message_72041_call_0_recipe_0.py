from sci_tools import terminal
import json,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print("=== panel composition ===")
p=json.load(open(R+"/results/panel.json"))
for x in p: print(x["candidate_id"],x["label"],"aar",x["aar"],"subs",x["n_substitutions"],"subsHash",x["sequence_hash"][:8])
print("\n=== IgDesign pool sizes / unique ===")
for tag in ["hcdr3_1shot","hcdr3_best100","hcdr123_1shot","hcdr123_best100"]:
    import csv
    rows=list(csv.DictReader(open(R+"/results/raw/"+tag+"_samples.csv")))
    keys=[c for c in rows[0] if c.startswith("hcdr")]
    print(tag,"n",len(rows),"unique CDR tuples",len(set(tuple(r[c] for c in keys) for r in rows)))
print("\n=== AntiBMPNN pool ===")
for scope in ["hcdr3","hcdr123"]:
    rows=list(csv.DictReader(open(R+"/results/raw/antibmpnn/"+scope+"/antibmpnn_results.csv")))
    print(scope,"n",len(rows),"unique VH",len(set(r["heavy_chain"] for r in rows)))
print("\n=== local predictor assets ===")
T16="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for p2 in [T16+"/inputs/abb3_weights/plddt-loss/best_second_stage.ckpt",T16+"/inputs/abb3_weights/language-loss/best_second_stage.ckpt",T16+"/inputs/abb3_weights/base-loss/best_second_stage.ckpt",T16+"/inputs/abb3_repo/src",R+"/inputs/6hhc_seqres.pdb",R+"/inputs/fv_osocimab.pdb"]:
    print(os.path.exists(p2),p2, os.path.getsize(p2) if os.path.isfile(p2) else "dir")
print(terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; free -g | head -2; flock -n /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock echo LOCK_FREE")["output"])