"""EV-0 reference-first lane gate (S3): local Boltz2 trimer prediction of the UNMODIFIED
trastuzumab Fv + HER2 construct, then the crystal-epitope recall gate.

Lane decision (frozen D1): the platform Boltz2 lane schedules pairs only (run_001 evidence:
3-entity payloads returned 2 pairwise dimer records; fresh-campaign reference job returned
VH-HER2 dimer records). A trimer with both Fv chains is required for retention metrics A-D,
so the LOCAL boltz twin is the primary evaluation lane for the trimer; the platform pair
lane remains the per-interface record source for matched comparison with run_001.
Payload: [HER2 607aa SEQRES construct, VH 120, VL 107] - same sequences as run_001/fresh
campaign payloads (no MSA server: single-sequence, matching the historical protocol).
Gate: recall_A = |predicted HER2 <5A contact set ∩ crystal 19-set| / 19 > 0 on the trimer.

Usage: s3_ev0_reference_lane.py [--fasta-only]   (writes fasta + launch script; use
--fasta-only to prepare without running; run the boltz command via the shared GPU lock).
"""
import json, sys, time
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
BOLTZ = "/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz"
OUT = RUN / "raw/ev0_reference_records"
OUT.mkdir(parents=True, exist_ok=True)

cands = json.load(open(RUN / "inputs/candidates_verified.json"))
REF_VH = cands["reference"]["VH"]; REF_VL = cands["reference"]["VL"]
HER2 = json.load(open(RUN / "inputs/her2_seqres.json"))["HER2_607"]

fa = OUT / "reference_trimer.fasta"
fa.write_text(">HER2\n" + HER2 + "\n>VH\n" + REF_VH + "\n>VL\n" + REF_VL + "\n")

cmd = [BOLTZ, "predict", str(fa), "--out_dir", str(OUT / "boltz_run"),
       "--cache", "/home/boltzmann10/.boltz", "--model", "boltz2",
       "--diffusion_samples", "1", "--seed", "20261123", "--write_full_pae"]
json.dump({"cmd": cmd, "fasta": str(fa), "sequences": {"HER2": len(HER2), "VH": len(REF_VH), "VL": len(REF_VL)},
           "model": "boltz2_conf (local), single-sequence, no MSA server", "seed": 20261123,
           "gpu_lock": "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"},
          open(OUT / "ev0_launch.json", "w"), indent=2)
print(json.dumps({"fasta": str(fa), "cmd": " ".join(cmd)}))
