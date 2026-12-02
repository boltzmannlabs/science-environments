#!/usr/bin/env python3
"""Predict matched ESMFold scFv models for task_013 this run.

One model load, identical settings for native + 4 candidates. PDBs carry
per-residue confidence in B-factor, matching the earlier matched evaluator.
"""
import json, os, re, sys
import torch
import esm
from esm.esmfold.v1.esmfold import output_to_pdb

RUN = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
PANEL = json.load(open(RUN + "/analysis/evaluation_panel.json"))
OUT = RUN + "/results/c5_results/structures/esmfold"
os.makedirs(OUT, exist_ok=True)

model = esm.pretrained.esmfold_v1()
model = model.eval().cuda()


def with_plddt(pdb_text, plddt):
    """Set B-factor column to per-residue pLDDT using CA records; keep native PDB numbering."""
    out_lines = []
    ai = 0
    for ln in pdb_text.splitlines():
        if ln.startswith(("ATOM", "HETATM")) and len(ln) >= 80:
            if ln[12:16].strip() == "CA" and ai < len(plddt):
                ln = ln[:60] + f"{plddt[ai]:6.2f}" + ln[66:]
                ai += 1
        out_lines.append(ln)
    assert ai == len(plddt), (ai, len(plddt))
    return "\n".join(out_lines) + "\n"


results = []
for rec in PANEL:
    cid = rec["candidate_id"]
    with torch.no_grad():
        out = model.infer([rec["scfv"]])
    pdb = output_to_pdb(out)[0]
    plddt = out["plddt"][0, :, 1].float().cpu().numpy().tolist()  # CA atom index 1
    assert len(plddt) == 244, (cid, len(plddt))
    path = f"{OUT}/esmfold_{cid}.pdb"
    with open(path, "w") as f:
        f.write(with_plddt(pdb, plddt))
    mean = round(sum(plddt) / len(plddt), 2)
    results.append({"candidate_id": cid, "scope": rec["scope"], "path": path,
                    "length": len(plddt), "mean_plddt": mean,
                    "scfv_sha256": __import__("hashlib").sha256(rec["scfv"].encode()).hexdigest()})
    print(cid, "mean pLDDT", mean, flush=True)
json.dump(results, open(RUN + "/analysis/esmfold_predictions.json", "w"), indent=2)
print("DONE")
