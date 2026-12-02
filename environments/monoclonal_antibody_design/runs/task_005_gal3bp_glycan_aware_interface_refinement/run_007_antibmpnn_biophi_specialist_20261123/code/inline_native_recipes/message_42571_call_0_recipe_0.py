from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
s04 = r'''#!/usr/bin/env python
"""s04: analyze a Multimer_Structure_Prediction bundle (5 AF2-M v3 models).
Per model: ipTM, pTM, pLDDT, E1-scoped pLDDT, antigen residue range (truncation check),
Fv-antigen contacts (<=5 A heavy atoms) with E1 subset, and mode flag (on-E1 / off-E1).
Usage: python s04_afm_analyze.py <bundle_dir> <out_json>
Chain layout: ColabFold multimer chain order = input order: A=VH, B=VL, C=antigen (verify by length).
"""
import json, os, sys, glob
import numpy as np
from scipy.spatial import cKDTree

bundle, out_json = sys.argv[1], sys.argv[2]
E1 = {202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281}
TEMPLATE_IF = set(range(274, 356))  # reference-template interface range (mature numbering)
sub = glob.glob(os.path.join(bundle, "*", "*_colabmult1_*"))
sub = [s for s in sub if os.path.isdir(s) and not s.endswith("_env") and not s.endswith("_pairgreedy")]
sub = sorted(sub, key=len)[0]
scores = sorted(glob.glob(os.path.join(sub, "*_scores_rank_*.json")))
pdbs = sorted(glob.glob(os.path.join(sub, "*_unrelaxed_rank_*.pdb")))
assert len(scores) == 5 and len(pdbs) == 5, (len(scores), len(pdbs))

def load_pdb(p):
    chains = {}
    for l in open(p):
        if l.startswith("ATOM"):
            ch = l[21]; rn = int(l[22:26]); b = l[60:66].strip()
            chains.setdefault(ch, {}).setdefault(rn, []).append((l[12:16].strip(), l[17:20].strip(), float(b), np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])))
    return chains

out = {"bundle": sub, "models": []}
for sp, pp in zip(scores, pdbs):
    sc = json.load(open(sp))
    rank = os.path.basename(sp).split("rank_")[1][:3]
    chains = load_pdb(pp)
    lens = {c: len(chains[c]) for c in chains}
    # identify chains by length: antigen is longest
    ag_c = max(lens, key=lens.get); ab_cs = [c for c in lens if c != ag_c]
    # E1 positions in predicted antigen numbering (1..N, mature = platform output starting at 1)
    ag_res = sorted(chains[ag_c]); ag_max = max(ag_res)
    e1_present = [r for r in E1 if r in chains[ag_c]]
    # per-residue pLDDT (CA B-factor)
    plddt = {c: {r: next(b for (nm, rn3, b, xyz) in chains[c][r] if nm == "CA") for r in chains[c]} for c in chains}
    e1_plddt = [plddt[ag_c][r] for r in e1_present]
    # contacts
    ab_xyz = np.array([xyz for c in ab_cs for r in chains[c] for (nm, rn3, b, xyz) in chains[c][r]])
    ag_xyz = np.array([xyz for r in ag_res for (nm, rn3, b, xyz) in chains[ag_c][r]])
    ag_res_index = []
    for r in ag_res:
        ag_res_index += [r] * len(chains[ag_c][r])
    d, idx = cKDTree(ab_xyz).query(ag_xyz)
    contact_ag_res = sorted({ag_res_index[i] for i in np.where(d <= 5.0)[0]})
    e1_contacts = sorted(set(contact_ag_res) & E1)
    template_contacts = sorted(set(contact_ag_res) & TEMPLATE_IF)
    out["models"].append({
        "rank": rank, "pdb": os.path.basename(pp), "iptm": sc.get("iptm"), "ptm": sc.get("ptm"),
        "ranking_score": sc.get("ranking_score"), "pldtt_mean": round(float(np.mean([plddt[c][r] for c in ab_cs for r in plddt[c]])), 2),
        "chain_lengths": lens, "antigen_chain": ag_c, "antigen_residues": [ag_res[0], ag_max], "e1_retained": len(e1_present) == 16,
        "e1_plddt_min": round(min(e1_plddt), 1) if e1_plddt else None, "e1_plddt_mean": round(float(np.mean(e1_plddt)), 1) if e1_plddt else None,
        "n_antigen_contact_residues_le5A": len(contact_ag_res), "E1_residues_contacted": e1_contacts, "template_interface_residues_contacted": template_contacts,
        "mode": ("on-E1/template" if (e1_contacts or len(template_contacts) >= 5) else "off-E1"),
        "contact_residue_range": [contact_ag_res[0], contact_ag_res[-1]] if contact_ag_res else None,
    })
out["summary"] = {
    "rank1": next((m for m in out["models"] if m["rank"] == "001"), out["models"][0]),
    "n_models": len(out["models"]),
    "modes": {m["rank"]: m["mode"] for m in out["models"]},
    "all_models_on_E1_or_template": all(m["mode"] == "on-E1/template" for m in out["models"]),
    "any_model_on_E1": any(m["E1_residues_contacted"] for m in out["models"]),
}
json.dump(out, open(out_json, "w"), indent=1)
print(json.dumps({"rank1_iptm": out["summary"]["rank1"]["iptm"], "rank1_mode": out["summary"]["rank1"]["mode"], "modes": out["summary"]["modes"], "e1_retained": out["summary"]["rank1"]["e1_retained"], "antigen_range": out["summary"]["rank1"]["antigen_residues"]}))
'''
(ROOT/"code/s04_afm_analyze.py").write_text(s04)
import subprocess
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s04_afm_analyze.py raw/tc01/CTRL-REF_s1_v2 raw/tc01/CTRL-REF_s1_v2/s1_analysis.json"], capture_output=True, text=True)
print("EXIT", r.returncode); print(r.stdout[-600:]); print("ERR", r.stderr[-800:])