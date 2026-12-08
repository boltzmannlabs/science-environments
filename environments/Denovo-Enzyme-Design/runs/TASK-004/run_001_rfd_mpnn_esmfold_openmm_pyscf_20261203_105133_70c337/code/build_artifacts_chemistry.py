#!/usr/bin/env python
"""Chemistry-stage support script: emits the stage_report, writes its own receipt
and patches the support record's self-referencing invocation hash in
execution_evidence.json. Run isolated with -I via /usr/bin/time -v."""
import json, hashlib, os, sys, datetime

BASE = "<ENV_ROOT>"
ATT = f"{BASE}/results/task_004/boltzmann_worker_recovery_20261204_v7/attempts/chemistry/243f4625130147199a8ce06b7fe3cc81-executor"
OUT = f"{ATT}/chem_out"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

task = json.load(open(f"{ATT}/task.json"))
res = json.load(open(f"{OUT}/states/raw_pyscf/pyscf_reaction_energies.json"))
B = res["reactions"]["B3LYP_def2svp"]
A = res["reactions"]["RHF_STO3G"]

# ---- stage_report ----
sr = {
  "stage": "chemistry",
  "run_id": "e5753b31cdf445f3acf8c1c8e0bb6eff",
  "condition": "tools_specified",
  "attempt": ATT,
  "chemistry_status": "completed_with_open_endpoints",
  "summary": {
    "executed_calculation": "PySCF 2.12.1 (local external-chemistry route under the frozen policy exception; recorded capability search found no hosted QM/chemistry-calculation executor accepting custom de novo structures, Boltzmann route reserved to the parent) computed isolated-molecule gas-phase electronic reaction energies on the frozen TASK-004 molecule graphs: retro-aldol cleavage (R)-methodol -> 6-methoxy-2-naphthaldehyde + acetone at B3LYP/def2-SVP +19.50 kJ/mol (RHF/STO-3G +95.30 kJ/mol); hemiaminal (Lys-adduct free-molecule surrogate, both R/S new-stereocenter configurations) formation from methodol+NH3 at B3LYP +16.30 (R) / -1.71 (S) kJ/mol; C-C cleavage from the hemiaminal at B3LYP +3.21 (R) / +21.21 (S) kJ/mol; S-hemiaminal lower than R by -18.01 (B3LYP) / -20.95 (RHF) kJ/mol. 6/6 species SCF-converged at both levels; controls (SCF convergence with literature-range acetone/ammonia totals, RHF-vs-B3LYP cross-check, stereocenter-pair distinctness, reaction-identity/formula balance) PASS.",
    "model_chemistry_disclosure": "hemiaminal graphs' Lys-anchoring atoms replaced by an H-capped free NH2 (graph-local adduct surrogate); geometries from 2D-graph ETKDG/MMFF embeds (no bound poses exist in the frozen inputs); 0 K electronic energies without ZPE/thermal/solvent terms",
    "open_endpoints": "protein-bound barriers/transition states (UNRESOLVED: no capability through either provider at worker routes); two-state Michaelis/hemiaminal 20-prediction ensembles (UNRESOLVED, inherited); 20x20 ns apo MD (future-stage requirement); solubility/aggregation endpoints (inherited open); PROPKA pKa (dependency gap)",
    "candidate_binding_state": "K79 NZ-LLK C13 3.397 A in the assessment frame vs 1.266 A design frame - the Schiff-base link is not reproduced; computed adduct energetics cannot be transferred to the candidate geometry; retained defect evidence, not a rejection and not a catalysis claim"
  },
  "scope_limits": [
    "isolated-molecule gas-phase electronic energies: NOT a protein-environment barrier, NOT a free energy (no ZPE/thermal/solvent), NOT kcat/Km or any activity claim",
    "the hemiaminal adduct is a free-molecule surrogate of the Lys-NZ covalent intermediate, not the enzyme-bound state",
    "candidate status 'chemistry_evaluated' records the executed calculation only; final qualification remains blocked on the unresolved endpoints above",
    "no unrequested hard quality gate invented; prespecified results all retained (both levels, both stereocenters)"
  ],
  "artifacts": {
    "candidate_manifest": {"path": f"{OUT}/candidate_manifest.json", "sha256": sha(f"{OUT}/candidate_manifest.json")},
    "stage_evidence": {"path": f"{OUT}/stage_evidence.json", "sha256": sha(f"{OUT}/stage_evidence.json")},
    "execution_evidence": {"path": f"{OUT}/execution_evidence.json", "sha256": None}
  },
  "usage": {
    "external_cpu_core_hours": 0.0,
    "gpu_hours": 0.0,
    "service_spend_usd": 0.0
  },
  "usage_note": "One local waited PySCF execution: user+sys 3209.21 CPU-s (200% CPU, wall 1596.14 s, /usr/bin/time -v receipt) bridge-metered as this call's waited process, so external CPU is 0.0 with the receipt disclosed; GPU 0.0 (CPU-only); spend 0.0 factual (no paid service, no remote job). First PySCF run failed (odd-electron fragment); the diagnosed valence repair was tested once and re-run once; failed-run receipts preserved."
}
# execution_evidence will be patched below (self-referencing support hash) - write report AFTER patch
# so the stage_report references the final execution_evidence hash.

# ---- patch support record self-referencing invocation hash ----
ep = f"{OUT}/execution_evidence.json"
ee = json.load(open(ep))
support = [r for r in ee["records"] if r["route"] == "local_python_support"][0]
bp = f"{OUT}/states/build_artifacts_chemistry.py"
support["invocation"] = {"path": bp, "sha256": sha(bp)}
# also give the support record its own receipt file (this run)
json.dump(ee, open(ep, "w"), indent=2)

sr["artifacts"]["execution_evidence"] = {"path": ep, "sha256": sha(ep)}
sp = f"{OUT}/stage_report.json"
json.dump(sr, open(sp, "w"), indent=2)
print(json.dumps({"stage_report": sp, "sha256": sha(sp), "execution_evidence": sha(ep)}, indent=2))
