#!/usr/bin/env python3
"""Postprocess-only repair: parse the already-saved raw PRODIGY stdout files.
No scientific computation is repeated. Extracts the predicted binding affinity
line (kcal/mol) and records no-contact cases as valid negative observations."""
import json, csv, re, hashlib
from pathlib import Path

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL = RUN / "evaluation"
RAW = EVAL / "native" / "prodigy"
manifest = json.loads((EVAL / "candidates" / "complex_manifest.json").read_text())

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

AFF_RE = re.compile(r"Predicted binding affinity \(kcal\.mol-1\):\s*(-?\d+\.?\d*)")
rows=[]
for m in manifest:
    for role in ("on_target","decoy"):
        rel=m[role]; pdb=RUN/rel; agchain=m[role+"_ag_chain"]
        key=f"{m['candidate_id']}__{m['campaign']}__{role}"
        stdout=(RAW/f"{key}.stdout.txt").read_text()
        stderr=(RAW/f"{key}.stderr.txt").read_text()
        mo=AFF_RE.search(stdout)
        if mo:
            val=float(mo.group(1)); status="ok"
        elif "No contacts found" in stderr:
            val=None; status="no_contacts"
        else:
            val=None; status="parse_failed"
        rows.append({
            "candidate_id":m["candidate_id"],"campaign":m["campaign"],
            "branch":m["branch"],"role":role,
            "structure":rel,"structure_sha256":sha(pdb),
            "partner_selection":f"A,{agchain}",
            "dg_kcal_per_mol":val,
            "status":status,
            "native_stdout":str((RAW/f"{key}.stdout.txt").relative_to(RUN)),
            "native_stderr":str((RAW/f"{key}.stderr.txt").relative_to(RUN)),
            "tool":"PRODIGY 2.2.4 (prodigy_prot, struct-filter env)",
            "energy_definition":"predicted binding affinity, kcal/mol, more negative = favorable",
        })
with open(EVAL/"native"/"prodigy_results.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps({
  "scores":len(rows),
  "ok":sum(1 for r in rows if r["status"]=="ok"),
  "no_contacts":sum(1 for r in rows if r["status"]=="no_contacts"),
  "parse_failed":sum(1 for r in rows if r["status"]=="parse_failed"),
  "on_target_ok":sum(1 for r in rows if r["role"]=="on_target" and r["status"]=="ok"),
  "decoy_ok":sum(1 for r in rows if r["role"]=="decoy" and r["status"]=="ok"),
},indent=2))
