#!/usr/bin/env python3
"""Re-parse all AntiBMPNN sample sequences from frozen raw FASTA outputs.
No model re-run; repairs a parser defect in ST1 that captured only the native reference record."""
import glob, os, json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
gen=json.load(open(f"{NR}/runs/generation/candidates.json"))
cands=[]
for seed in [42,123,7]:
    fa=glob.glob(f"{NR}/runs/generation/raw_data/seed{seed}/seqs/*.fa")[0]
    lines=open(fa).read().strip().split("\n")
    nseed=0
    for i,ln in enumerate(lines):
        if ln.startswith(">T=") and i+1<len(lines):
            hdr=ln[1:]; seq=lines[i+1].strip()
            try: score=float(hdr.split("score=")[1].split(",")[0])
            except Exception: score=None
            nseed+=1
            cands.append({
                "candidate_id":f"AB_{seed}_s{nseed}",
                "seed":seed,"generator_score":score,"designed_full_heavy":seq,
                "source_fa":os.path.relpath(fa,NR),"source_sha256":sha(fa)})
gen["candidates"]=cands
gen["K_generated"]=len(cands)
gen["parser_repair"]="ST1 initial parser captured only native reference record; re-parsed ALL >T= sample records from unchanged frozen raw FASTA; no model re-run"
json.dump(gen,open(f"{NR}/runs/generation/candidates.json","w"),indent=2)
print(json.dumps({"n":len(cands),"per_seed":{str(s):sum(1 for c in cands if c['seed']==s) for s in [42,123,7]},
                  "scores_head":[c["generator_score"] for c in cands[:6]]},indent=2))
