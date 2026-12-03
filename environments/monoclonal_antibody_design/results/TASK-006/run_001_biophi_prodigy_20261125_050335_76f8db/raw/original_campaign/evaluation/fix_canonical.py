#!/usr/bin/env python3
"""Fix AntiBMPNN CANONICAL files to backbone-only (consistent with assessment).
Deterministic, no recomputation of designed sequences or coordinates."""
import json, hashlib
from pathlib import Path
RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL=RUN/"evaluation"; CAND=EVAL/"candidates"; CANON=EVAL/"structures"/"canonical"
tabs=json.loads((CAND/"candidate_table.json").read_text())
CDRSET=set(range(26,36))|set(range(55,61))|set(range(102,118))
allowed={"N","CA","C","O","CB"}
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
n=0
for c in tabs["candidates"]:
    if c["branch"]!="antibmpnn_frozen_backbone": continue
    cid=c["candidate_id"]; seq=c["sequence"]
    # rebuild from assessment HA structure's chain A (already clean), writing parent numbering
    src=RUN/"evaluation/structures/assessment"/f"{cid}_on_HA.pdb"
    dst=CANON/f"{cid}_canonical.pdb"
    with open(src) as fh, open(dst,"w") as out:
        for line in fh:
            if line.startswith("ATOM") and line[21]=="A":
                ri=int(line[22:26].strip())
                if ri in CDRSET and line[12:16].strip() not in allowed:
                    continue
                out.write(line)
        out.write("END\n")
    c["canonical_sha256"]=sha(dst)
    c["canonical_preparation"]="backbone-only CDR model (N,CA,C,O,CB) on retained parent pose"
    n+=1
(CAND/"candidate_table.json").write_text(json.dumps(tabs,indent=2))
print("fixed canonical files:",n)
