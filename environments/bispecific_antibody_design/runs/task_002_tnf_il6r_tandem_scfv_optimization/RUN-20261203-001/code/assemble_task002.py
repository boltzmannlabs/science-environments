#!/usr/bin/env python3
"""Assemble run/results/evaluation records for task_002 RUN-20261203-001 with real SHA-256 checksums."""
import hashlib, json, os, csv, datetime

NEW = "/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design"
TASK = "task_002_tnf_il6r_tandem_scfv_optimization"
RUN = "RUN-20261203-001"
RES = f"{NEW}/results/{TASK}/{RUN}"
RUNS = f"{NEW}/runs/{TASK}/{RUN}"
EVAL = f"{NEW}/benchmark/evaluation/{TASK}/{RUN}"
NOW = "2026-12-07T00:00:00Z"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def rel(p, root):
    return os.path.relpath(p, root)

# ---------- input manifest ----------
input_files = {
    "complexes/model_1_complex_tnf.pdb": "Boltz-2 predicted model-1 tandem scFv + TNF-alpha complex (doc_id 6b11682fa2055e5de5161d80, model 1)",
    "complexes/model_1_complex_il6r.pdb": "Boltz-2 predicted model-1 tandem scFv + IL-6R complex (same job, model 2)",
    "complexes/pdbs_outputs.zip": "raw Boltz-2 artifact bundle",
    "model_1_tandem_scFv.fasta": "assumed model-1 tandem scFv sequence (492 aa)",
    "model_1_complex_input.fasta": "3-chain Boltz-2 input (tandem scFv, TNF-alpha, IL-6R)",
    "model_1_sequences.json": "domain boundaries and assumption record",
    "architecture_inventory.md": "8-architecture design space (Heravi et al. 2025 Fig. 3 / Table S6)",
    "candidates.csv": "8-candidate panel with status flags",
}
manifest = {
    "task_id": TASK, "run_id": RUN, "generated_utc": NOW,
    "molecular_inputs": [
        {"file": f, "role": r, "sha256": sha256(f"{RES}/{f}")}
        for f, r in input_files.items()
    ],
    "source_references": [
        {"id": "3WD5", "role": "TNF-alpha + adalimumab Fab crystal structure (RCSB)"},
        {"id": "1N26", "role": "IL-6R-related reference structure (RCSB); identity not fully re-verified this run"},
        {"id": "8J6F", "role": "IL-6R + tocilizumab structure (RCSB)"},
        {"id": "DOI:10.1007/s00253-025-13596-x", "role": "Heravi et al. 2025, Appl Microbiol Biotechnol 109:217 (PMC12511189)"},
    ],
    "unresolved_identities": [
        "Exact model-#1 definition (linker type, His-tag position, VH/VL order): supplementary ESM1 bot-walled; assumption declared in model_1_sequences.json",
        "1N26 chain/receptor context not fully re-verified",
    ],
}
with open(f"{RUNS}/input_manifest.json", "w") as f:
    json.dump(manifest, f, indent=2)

# ---------- resolved config (copy of profile + effective runtime settings) ----------
resolved = json.load(open(f"{NEW}/config/tasks/{TASK}/{RUN}.json"))
resolved["effective_runtime"] = {
    "gmx_version": "2024.3-conda_forge",
    "gmx_binary": "/home/boltzmann10/anaconda3/envs/task002_md/bin/gmx",
    "threads": "1 MPI x 40 OpenMP (CPU only; conda build has no CUDA offload)",
    "emtol_kj_mol_nm": 250.0,
    "em_converged": "Fmax < 250 in 9472 steps",
    "system_atoms": 179121,
    "protein_residues": 649,
    "protein_heavy_plus_H_atoms": 9686,
    "waters": 169101,
    "ions": {"NA": 164, "CL": 170},
    "box_nm": [13.69762, 13.69762, 9.68568],
    "planned_production": "100 ns, dt 0.002 ps (md.mdp)",
    "seeds": {"nvt_gen_vel": "12345 (when gen_vel was enabled)"},
}
with open(f"{RUNS}/resolved_config.json", "w") as f:
    json.dump(resolved, f, indent=2)

# ---------- run.json ----------
run_json = {
    "task_id": TASK,
    "run_id": RUN,
    "configuration": rel(f"{NEW}/config/tasks/{TASK}/{RUN}.json", NEW),
    "status": "partial",
    "stages": {
        "design_space_inventory": "completed",
        "construct_assembly": "completed (model #1 assumed definition, flagged)",
        "structure_prediction": "completed (Boltz-2 remote job 6b11682fa2055e5de5161d80)",
        "interface_analysis": "completed (static geometry, heavy-atom contacts < 4.5 A)",
        "md_system_preparation": "completed (PDBFixer -> pdb2gmx -> solvate -> EM converged)",
        "md_equilibration": "failed (NVT LINCS/settle failure at steps 0-2; diagnostics retained)",
        "md_production": "not_reached",
        "rmsd_mmgbsa_metrics": "not_reached",
        "benchmark_comparison": "completed as NOT_COMPARABLE rows (no computed values)",
    },
    "results": rel(RES, NEW),
    "limitations": [
        "No trajectory or MM/GBSA numbers exist; published model-1 RMSD (0.73 nm) and MM/GBSA (-60 kcal/mol) cannot be compared",
        "Model-#1 architecture definition is an assumption (ESM inaccessible)",
        "GROMACS build lacks CUDA offload; CPU-only execution under shared gpu_0.lock",
    ],
    "generated_utc": NOW,
}
with open(f"{RUNS}/run.json", "w") as f:
    json.dump(run_json, f, indent=2)

# ---------- provenance.json (results) ----------
produced = []
for root, _, files in os.walk(RES):
    for fn in sorted(files):
        p = os.path.join(root, fn)
        produced.append({"path": rel(p, NEW), "sha256": sha256(p), "bytes": os.path.getsize(p)})
prov = {
    "task_id": TASK, "run_id": RUN, "generated_utc": NOW,
    "run_record": rel(f"{RUNS}/run.json", NEW),
    "configuration": rel(f"{NEW}/config/tasks/{TASK}/{RUN}.json", NEW),
    "artifacts": produced,
}
with open(f"{RES}/provenance.json", "w") as f:
    json.dump(prov, f, indent=2)

print("wrote input_manifest.json, resolved_config.json, run.json, provenance.json")
print("artifacts checksummed:", len(produced))