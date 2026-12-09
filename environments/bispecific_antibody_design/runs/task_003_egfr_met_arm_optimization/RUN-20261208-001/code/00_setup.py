#!/usr/bin/env python3
"""RUN-20261208-001 setup: input snapshots, hashes, run/config/manifest records.

Writes exclusively under RUN-20261208-001 trees (runs/, config/, results/,
benchmark/evaluation/). Previous runs are read-only sources.
"""
import hashlib, json, os, shutil, sys, zipfile
from datetime import datetime, timezone

ENV = "/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design"
TASK = "task_003_egfr_met_arm_optimization"
RUN = "RUN-20261208-001"
PREV = "RUN-20261203-001"
RUNS = f"{ENV}/runs/{TASK}/{RUN}"
RESULTS = f"{ENV}/results/{TASK}/{RUN}"
BENCH = f"{ENV}/benchmark/evaluation/{TASK}/{RUN}"
CONFIG = f"{ENV}/config/tasks/{TASK}/{RUN}.json"
PREV_RUNS = f"{ENV}/runs/{TASK}/{PREV}"

def now(): return datetime.now(timezone.utc).isoformat()

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    for d in (f"{RUNS}/inputs/pdb", f"{RUNS}/inputs/boltz2_reuse", f"{RUNS}/inputs/remote",
              f"{RUNS}/inputs/stabddg", f"{RUNS}/logs", RESULTS, BENCH,
              f"{RESULTS}/structures", f"{RESULTS}/native_scores"):
        os.makedirs(d, exist_ok=True)

    # --- snapshot source structure (renumbered 1YY9 from prior run; original RCSB 1YY9) ---
    src_pdb = f"{PREV_RUNS}/inputs/stabddg/pdbs/1yy9.pdb"
    dst_pdb = f"{RUNS}/inputs/pdb/1yy9.pdb"
    shutil.copyfile(src_pdb, dst_pdb)
    assert sha256(dst_pdb) == sha256(src_pdb)

    # --- build 2-chain scan complex A=EGFR, B=VL (renumbered VL chain C -> B) ---
    def extract_ab(out_path, src_chain, dst_chain):
        with open(dst_pdb) as fin, open(out_path, "w") as fout:
            for line in fin:
                if line.startswith(("ATOM", "HETATM", "TER")):
                    c = line[21]
                    if c == "A":
                        fout.write(line)
                    elif c == src_chain:
                        fout.write(line[:21] + dst_chain + line[22:])
                elif line.startswith("END"):
                    fout.write("END\n")
    extract_ab(f"{RUNS}/inputs/pdb/scan_vl_ab.pdb", "C", "B")
    # sanity: count residues per chain in the new file
    chains = {}
    for line in open(f"{RUNS}/inputs/pdb/scan_vl_ab.pdb"):
        if line.startswith("ATOM"):
            chains.setdefault(line[21], set()).add(int(line[22:26]))
    assert len(chains.get("A", ())) > 500 and len(chains.get("B", ())) == 211, chains.keys()

    # --- reuse prior Boltz-2 model PDBs; build Prodigy model-complex zip ---
    pairs = {"wt": f"{PREV_RUNS}/inputs/boltz2_wt/pdbs_outputs.zip",
             "h1": f"{PREV_RUNS}/inputs/boltz2_h1/pdbs_outputs.zip",
             "h": f"{PREV_RUNS}/inputs/boltz2_h_corrected/pdbs_outputs.zip"}
    stage = f"{RUNS}/inputs/boltz2_reuse/_stage"
    os.makedirs(stage, exist_ok=True)
    zip_members = {}
    for var, zp in pairs.items():
        with zipfile.ZipFile(zp) as z:
            for member, outname in (("boltz_pdb/1_model_0.pdb", f"{var}_pair1_vl_vh.pdb"),
                                    ("boltz_pdb/2_model_0.pdb", f"{var}_pair2_vl_egfr.pdb")):
                data = z.read(member)
                p = f"{stage}/{outname}"
                with open(p, "wb") as f: f.write(data)
                zip_members[outname] = p
    with zipfile.ZipFile(f"{RUNS}/inputs/remote/prodigy_model_complexes.zip", "w") as z:
        for name, p in zip_members.items():
            z.write(p, name)

    # --- input manifest with SHA-256 ---
    def entry(path, role, note=""):
        rel = os.path.relpath(path, ENV)
        return {"path": rel, "sha256": sha256(path), "role": role, "note": note}

    manifest = {
        "task_id": TASK, "run_id": RUN, "generated": now(),
        "molecular_inputs": {
            "pdb_id": "1YY9", "description": "cetuximab Fab (VL chain C, VH chain D) + EGFR domain 1 (chain A); renumbered 1-based snapshot",
            "snapshot_provenance": f"copied byte-identical from runs/{TASK}/{PREV}/inputs/stabddg/pdbs/1yy9.pdb (original RCSB 1YY9)",
            "chains": {"A": "EGFR D1", "C": "VL (211 aa)", "D": "VH (220 aa)"},
            "patent_mapping": "WO2017076492A1 hu225-L/M/H (SEQ IDs 43-46) -> 1YY9 numbering: S58R->S53R(VH), N108Y->N92Y(VL), T109D->T100D(VH), N109E->N93E(VL), T116N->T96N(VL)",
        },
        "inputs": [
            entry(dst_pdb, "primary_complex", "1YY9 renumbered snapshot; StaB-ddG + Prodigy input"),
            entry(f"{RUNS}/inputs/pdb/scan_vl_ab.pdb", "remote_scan_input", "A=EGFR D1, B=VL; stability-binding-ddg scan input (new VL CDR-L3 positions)"),
            entry(f"{RUNS}/inputs/remote/prodigy_model_complexes.zip", "remote_prodigy_input", "6 Boltz-2 model PDBs reused from RUN-20261203-001 (wt/h1/h; pair1=VL+VH, pair2=VL+EGFR)"),
            entry(f"{ENV}/benchmark/definitions/{TASK}/reference.md", "benchmark_definition", "source panel + published Rosetta/assay values"),
            entry(f"{ENV}/benchmark/reference_data/published_metrics.csv", "published_reference", "task-003 rows are the frozen source labels"),
            entry(f"{ENV}/tasks/{TASK}/task.md", "task_spec", ""),
            entry(f"{ENV}/ENVIRONMENT_SPEC.md", "environment_contract", ""),
            entry(f"{ENV}/MODELS_AND_TOOLS.md", "tool_catalog", ""),
        ],
        "reused_prior_results": [
            {"artifact": f"runs/{TASK}/{PREV}/inputs/boltz2_wt|boltz2_h1|boltz2_h_corrected/pdbs_outputs.zip",
             "doc_ids": {"wt": "6b165a1029f8dfc6f002c931", "h1": "6b165d9153fd646b9b7a0113", "h": "6b16637a774c7c28d6a0ef12"},
             "policy": "REUSED_NOT_RESUBMITTED per plugin guidance (equivalent jobs already completed; artifacts archived)"},
            {"artifact": f"runs/{TASK}/{PREV}/inputs/boltzmann_scan/output.csv",
             "doc_id": "6b164fb8c6a4dbe3fbcf14ff",
             "policy": "prior remote VH-53/100 scan cited as RELATED_BASELINE exploration; not resubmitted (equivalent job)"},
        ],
        "literature": [
            {"ref": "Sellmann et al. 2016, J Biol Chem 291:26178-26192 (PMC5122778)", "use": "source panel Table 1; affinity-attenuation rationale for bispecific EGFR x c-MET"},
            {"ref": "WO2017076492A1", "use": "hu225-L/M/H mutation recovery (SEQ IDs 43-46)"},
        ],
    }
    with open(f"{RUNS}/input_manifest.json", "w") as f:
        json.dump(manifest, f, indent=1)

    # --- resolved config + task config ---
    cfg = {
        "task_id": TASK, "run_id": RUN, "execution_mode": "fixed_panel_assessment_plus_permitted_extension",
        "config_version": "1.0", "created": now(),
        "declared_objective": "attenuation of the EGFR-arm affinity (source-program rationale: affinity-attenuated EGFR arm improves selectivity/toxicity window), with structure preservation and MET/SEED context untouched (no MET chain in this template; extension edits restricted to EGFR-arm CDR positions)",
        "methods": {
            "w0_validation_interface": {"tool": "Bio.PDB (ShrakeRupley SASA, NeighborSearch contacts)", "env": "stabddg"},
            "w2_stabddg_local": {"tool": "StaB-ddG local", "env": "stabddg", "checkpoint": "/home/boltzmann10/platform_tools/BOLTPRO_UPDATED_TOOLS_20261203/stabddg/weights/model_ckpts/stabddg.pt",
                                  "ensemble": 20, "seed": 0, "noise_level": 0.1, "batch_size": 10000, "device": "cuda",
                                  "sign_convention": "negative = stronger binding (upstream docs; local README contradicts - flagged, upstream adopted)",
                                  "matched_controls": "WT=0.0 reference; panel singles+triple rescored identically"},
            "w3_orthogonal": {"prodigy_crystal": "Boltzmann API Prodigy on 1YY9 CD_A (RELATED_BASELINE affinity)",
                              "prodigy_models": "Boltzmann API Prodigy on reused Boltz-2 model complexes",
                              "remote_scan": "Boltzmann API stability-binding-ddg on scan_vl_ab.pdb (new VL CDR-L3 exploration)",
                              "boltz2_panel": "REUSED from RUN-20261203-001 (job ids in input_manifest.reused_prior_results)"},
            "w4_extension": {"edit_mask": "VH positions {53,100} and VL positions {92,93,96} only (CDR-H1/CDR-H3/CDR-L3); systematic singles 19 aa/position; Cys excluded at shortlist per source protocol; combinations of top attenuators scored; zero-drift audit on all protected positions"},
            "w5_developability": {"tool": "Boltzmann API Antibody_Prediction (deepsp_descriptors, deepstabp_prediction, deepviscosity, polyxpert) on WT/H/top-design VH+VL pairs"},
        },
        "inputs": manifest["molecular_inputs"],
        "budget": {"local_gpu": "RTX 3090 24 GB (StaB-ddG)", "remote": "Boltzmann API (Prodigy, stability-binding-ddg, Boltz-2, Antibody_Prediction)"},
        "resolved_paths": {"task": f"tasks/{TASK}/task.md", "run": f"runs/{TASK}/{RUN}/", "results": f"results/{TASK}/{RUN}/",
                            "benchmark_definition": f"benchmark/definitions/{TASK}/reference.md",
                            "benchmark_evaluation": f"benchmark/evaluation/{TASK}/{RUN}/"},
    }
    with open(f"{RUNS}/resolved_config.json", "w") as f: json.dump(cfg, f, indent=1)
    with open(CONFIG, "w") as f: json.dump(cfg, f, indent=1)

    # --- run.json ---
    run_json = {
        "task_id": TASK, "task_name": "TASK-003-egfr-met-arm-optimization", "run_id": RUN,
        "environment": "bispecific_antibody_design", "status": "running", "started": now(),
        "workflows_planned": ["W0_verification_interface_decomposition", "W1_reference_reconstruction",
                               "W2_primary_mechanistic_stabddg_panel", "W3_orthogonal_cross_validation",
                               "W4_permitted_attenuation_extension", "W5_developability_screening",
                               "BENCHMARK_frozen_comparison"],
        "results_dir": f"results/{TASK}/{RUN}/", "benchmark_evaluation_dir": f"benchmark/evaluation/{TASK}/{RUN}/",
        "configuration": f"config/tasks/{TASK}/{RUN}.json",
        "prior_run_preserved": f"runs/{TASK}/{PREV}/ (untouched; Boltz-2 artifacts reused, not resubmitted)",
        "remote_jobs": [],
    }
    with open(f"{RUNS}/run.json", "w") as f: json.dump(run_json, f, indent=1)

    print("SETUP OK")
    print("1yy9.pdb sha256:", sha256(dst_pdb)[:16], "...")
    print("scan_vl_ab chains:", {k: len(v) for k, v in chains.items()})
    print("prodigy zip members:", sorted(zip_members))

if __name__ == "__main__":
    main()
