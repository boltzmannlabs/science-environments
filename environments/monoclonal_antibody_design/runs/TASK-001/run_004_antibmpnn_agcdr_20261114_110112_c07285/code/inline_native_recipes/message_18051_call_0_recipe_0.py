import json, os, shutil, datetime, yaml
BASE = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
RUN = BASE + "/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched"
RES = BASE + "/results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched"

# 1) copy predicted PDBs to results/structures
os.makedirs(RES + "/structures", exist_ok=True)
n = 0
for cid in ["REFERENCE"] + ["T001-C%03d" % i for i in range(1, 9)]:
    zdir = RUN + "/inputs/boltz2_reference" if cid == "REFERENCE" else RUN + "/inputs/boltz2_candidates/" + cid
    z = zipfile.ZipFile(zdir + "/pdbs_outputs.zip") if False else None
import zipfile
for cid in ["REFERENCE"] + ["T001-C%03d" % i for i in range(1, 9)]:
    zdir = RUN + "/inputs/boltz2_reference" if cid == "REFERENCE" else RUN + "/inputs/boltz2_candidates/" + cid
    z = zipfile.ZipFile(zdir + "/pdbs_outputs.zip")
    for name in z.namelist():
        if name.endswith(".pdb"):
            rec = os.path.basename(name).split("_")[0]
            out = RES + "/structures/%s_rec%s_model0.pdb" % (cid, rec)
            open(out, "wb").write(z.read(name))
            n += 1
print("structures copied:", n)

# 2) update run.yaml
ry = RUN + "/run.yaml"
doc = yaml.safe_load(open(ry))
doc["status"] = "complete"
doc["completed_utc"] = "2026-11-14T13:5x:00Z"
doc["stages"] = [
    {"stage": "S0_prep", "status": "complete", "outputs": ["inputs/complex_hl_a_seqres.pdb"]},
    {"stage": "S1_design", "status": "complete", "tool": "AntiBMPNN", "doc_id": "6af8461a9850a93adf67cb88", "output": "inputs/antibmpnn_results.zip"},
    {"stage": "S2_structure", "status": "complete", "tool": "Boltz2", "n_jobs": 9, "output": "inputs/boltz2_reference + inputs/boltz2_candidates/*"},
    {"stage": "S3_affinity", "status": "complete", "tool": "Prodigy", "n_jobs": 9, "output": "inputs/prodigy/*/prodigy.csv"},
    {"stage": "S4_evaluation", "status": "complete", "output": "results/.../raw/evaluation.csv"},
]
yaml.safe_dump(doc, open(ry, "w"), sort_keys=False)
print("run.yaml updated")

# 3) update config JSON status
cfgp = BASE + "/configs/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched.json"
if os.path.exists(cfgp):
    cfg = json.load(open(cfgp))
    cfg["status"] = "complete"
    cfg["completed_utc"] = "2026-11-14"
    json.dump(cfg, open(cfgp, "w"), indent=2)
    print("config updated:", cfgp)
else:
    print("config not found at", cfgp)

# 4) append execution log to workflow.md
wf = RUN + "/workflow.md"
add = """

## Execution log (2026-11-14, continued)
- AntiBMPNN winning job 6af8461a9850a93adf67cb88 (attempt 5 after 4 input-format failures; root cause per-atom residue renumbering in stage0; fixed by stage0b per-residue renumber + SEQRES/TER/END).
- 40 generations -> 40/40 edit-mask-clean, 38 unique (2 dup pairs). candidates.json.
- Boltz2 matched predictions: REFERENCE (old account doc 6af84747445ae94313c3a9ae) + 8 candidates (new account docs in boltz2_submissions.json) — key rotated mid-run after credits exhausted; identical protocol both accounts.
- Prodigy: first 9 jobs failed (nested zip: "no nonempty PDB files at supported archive level"); one corrected resubmission each with flat zips -> all Success.
- Evaluation: results/.../raw/evaluation.{csv,json}; lead candidate T001-C008 (6 CDR muts; dG -10.6/-9.6; ipTM 0.81 vs ref 0.34).
- Full results write-up: results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/results.md
"""
open(wf, "a").write(add)
print("workflow.md appended")