"""EV-0 reference-first lane gate (S3): local Boltz2 trimer prediction of the UNMODIFIED
trastuzumab Fv + HER2 construct, then the crystal-epitope recall gate.

Lane decision (frozen D1): the platform Boltz2 lane schedules pairs only (run_001 evidence:
3-entity payloads returned 2 pairwise dimer records; fresh-campaign reference job returned
VH-HER2 dimer records). A trimer with both Fv chains is required for retention metrics A-D,
so the LOCAL boltz twin is the primary evaluation lane; the platform pair lane remains the
per-interface record source only if needed for cross-checks.
Payload: [HER2 607aa SEQRES construct, VH 120, VL 107] - same sequences as run_001/fresh
campaign payloads (no MSA server: single-sequence, matching the historical protocol that
produced comparable confidences).
Gate: recall_A = |predicted HER2 <5A contact set ∩ crystal 19-set| / 19 > 0 on the trimer.
Outputs under raw/ev0_reference_records/.
"""
import json, subprocess, sys, time, os
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
BOLTZ = "/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz"
PY = "/home/boltzmann10/anaconda3/envs/struct-filter/bin/python"
LOCK = "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"
OUT = RUN / "raw/ev0_reference_records"
OUT.mkdir(parents=True, exist_ok=True)

manifest = json.load(open(RUN / "inputs/prep_manifest.json"))
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
REF_VH = cands["reference"]["VH"]; REF_VL = cands["reference"]["VL"]
HER2 = json.load(open(RUN / "inputs/her2_seqres.json"))["HER2_607"]

# fasta input for local boltz (single-sequence, no MSA)
fa = OUT / "reference_trimer.fasta"
fa.write_text(">HER2\n" + HER2 + "\n>VH\n" + REF_VH + "\n>VL\n" + REF_VL + "\n")

cmd = [BOLTZ, "predict", str(fa), "--out_dir", str(OUT / "boltz_run"),
       "--cache", "/home/boltzmann10/.boltz", "--model", "boltz2_conf",
       "--no_msa", "--recycles", "3", "--diffusion_samples", "1", "--seed", "20261123"]
log = open(OUT / "ev0_boltz.log", "w")
t0 = time.time()
proc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, text=True)
dt = time.time() - t0
print(json.dumps({"cmd": " ".join(cmd), "exit": proc.returncode, "seconds": round(dt, 1)}))
