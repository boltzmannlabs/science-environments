#!/usr/bin/env python
"""Run PRODIGY 2.2.4 (struct-filter env) on every on-target and decoy complex,
retaining raw native output. Identical partner selection / protocol across panel."""
import json, subprocess, hashlib, csv
from pathlib import Path

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL = RUN / "evaluation"
RAW = EVAL / "native" / "prodigy"
RAW.mkdir(parents=True, exist_ok=True)
PRODIGY = "/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy"
manifest = json.loads((EVAL / "candidates" / "complex_manifest.json").read_text())

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

rows=[]
for m in manifest:
    for role in ("on_target","decoy"):
        rel=m[role]
        pdb=RUN/rel
        agchain=m[role+"_ag_chain"]
        key=f"{m['candidate_id']}__{m['campaign']}__{role}"
        outfile=RAW/f"{key}.txt"
        # -q prints "name<TAB>value"; full output retained for provenance
        cmd=[PRODIGY,str(pdb),"--selection","A",agchain]
        proc=subprocess.run(cmd,capture_output=True,text=True)
        out=proc.stdout.strip()
        (RAW/f"{key}.stdout.txt").write_text(proc.stdout)
        (RAW/f"{key}.stderr.txt").write_text(proc.stderr)
        # parse value
        val=None
        for line in out.splitlines():
            parts=line.split()
            if len(parts)>=2:
                try:
                    val=float(parts[-1]); break
                except ValueError:
                    continue
        rows.append({
            "candidate_id":m["candidate_id"],"campaign":m["campaign"],
            "branch":m["branch"],"role":role,
            "structure":rel,"structure_sha256":sha(pdb),
            "partner_selection":f"A,{agchain}",
            "dg_kcal_per_mol":val,
            "status":"ok" if val is not None else "parse_failed",
            "returncode":proc.returncode,
            "native_stdout":str((RAW/f"{key}.stdout.txt").relative_to(RUN)),
            "native_stderr":str((RAW/f"{key}.stderr.txt").relative_to(RUN)),
            "tool":"PRODIGY 2.2.4 (prodigy_prot, struct-filter env)",
        })
        print(key, val, proc.returncode, flush=True)

with open(EVAL/"native"/"prodigy_results.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print(json.dumps({"scores":len(rows),"ok":sum(1 for r in rows if r["status"]=="ok"),
                  "failed":[r["candidate_id"]+"/"+r["role"] for r in rows if r["status"]!="ok"]},indent=2))
