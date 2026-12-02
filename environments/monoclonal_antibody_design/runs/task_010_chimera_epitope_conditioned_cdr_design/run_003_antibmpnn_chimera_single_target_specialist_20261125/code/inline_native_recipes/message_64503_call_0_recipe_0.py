from sci_tools import terminal
import json, hashlib, os
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Make runs/generation/raw a FILE manifest (preserve raw dir as raw_data/)
rawdir=f"{NR}/runs/generation/raw"
if os.path.isdir(rawdir):
    os.rename(rawdir, f"{NR}/runs/generation/raw_data")
    inv=[]
    for root,_,files in os.walk(f"{NR}/runs/generation/raw_data"):
        for f in sorted(files):
            p=os.path.join(root,f); inv.append({"path":os.path.relpath(p,NR),"sha256":sha(p),"bytes":os.path.getsize(p)})
    json.dump({"raw_generation_inventory":inv,"n_files":len(inv)},open(rawdir,'w'),indent=2)
# reparse script references raw/ -> fix to raw_data
sp=f"{NR}/code/ST1_reparse.py";s=open(sp).read().replace("/raw/seed","/raw_data/seed");open(sp,'w').write(s)
# re-parse candidates from relocated raw (hashes unchanged content)
r=terminal(f"/home/boltzmann10/anaconda3/bin/python {sp}",timeout=30);print("reparse:",r["output"][:300])
# ST1 evidence needs raw file hash
ev=json.load(open(f"{NR}/work/st1_evidence.json"));ev["artifacts"][1]={"path":f"{NR}/runs/generation/raw","sha256":sha(rawdir)}
json.dump(ev,open(f"{NR}/work/st1_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage ST1_generate --evidence {NR}/work/st1_evidence.json 2>&1",timeout=30);print("ST1 validate:",r["output"][:500])
