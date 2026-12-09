#!/usr/bin/env python3
"""RUN-20261208-001 Stage-2: generate and run Boltz-2 complex predictions.

Pairs:
  Benchmark (9): all published construct-antigen pairs from Table 5.
  New designs (8): ND1-G4, ND2-E3, ND3-V2E3, ND4-V2G2E2G2 x {TNF, IL23}.
Chains: tandem construct = A; TNF monomer = B; IL-23: p19 = B, p40 = C.
Output: runs/<task>/RUN-20261208-001/boltz2_predictions/<pair>/
"""
import json, subprocess, sys, time
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
INP = RUN / "inputs"
PRED = RUN / "boltz2_predictions"
PRED.mkdir(exist_ok=True)
BOLTZ = "/home/boltzmann10/anaconda3/envs/mosaic-local/bin/boltz"
LOG = RUN / "logs" / "boltz2_driver.log"
LOG.parent.mkdir(exist_ok=True)

cons = json.loads((RUN / "code" / "constructs.json").read_text())
seq_by_id = {c["id"]: c["sequence"] for c in cons["constructs"]}
ag = cons["antigens"]

# Antigen sequences (observed chains, gap-concatenated as in the source panel reconstruction)
TNF = ag["TNF-alpha"]
P19 = ag["IL-23_p19"]
P40 = ag["IL-23_p40"]

pairs = []
for cid in ["Bsn1", "Bsn3-1", "Bsn2", "Bsn4", "Bsn5", "Bsn6", "Bsn7"]:
    pairs.append((cid, "TNF"))
for cid in ["Bsn1", "Bsn3-1"]:
    pairs.append((cid, "IL23"))
for cid in ["ND1-G4", "ND2-E3", "ND3-V2E3", "ND4-V2G2E2G2"]:
    pairs.append((cid, "TNF"))
    pairs.append((cid, "IL23"))

assert len(pairs) == 17, len(pairs)
missing = [cid for cid, _ in pairs if cid not in seq_by_id]
assert not missing, f"missing constructs: {missing}"

def log(msg):
    line = f"[{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}] {msg}"
    print(line, flush=True)
    with LOG.open("a") as f:
        f.write(line + "\n")

def make_yaml(cid, target, path):
    c = seq_by_id[cid]
    entries = [("A", c)]
    if target == "TNF":
        entries.append(("B", TNF))
    else:
        entries.append(("B", P19))
        entries.append(("C", P40))
    lines = ["sequences:"]
    for ch, s in entries:
        lines.append(f"  - protein:")
        lines.append(f"      id: [{ch}]")
        lines.append(f"      sequence: {s}")
    path.write_text("\n".join(lines) + "\n")

manifest = []
jobs = []
for cid, target in pairs:
    pid = f"{cid}__{target}"
    d = PRED / pid
    d.mkdir(exist_ok=True)
    y = d / f"{pid}.yaml"
    make_yaml(cid, target, y)
    jobs.append((pid, y, d))

log(f"generated {len(jobs)} prediction inputs")
only = sys.argv[1] if len(sys.argv) > 1 else None
for pid, y, d in jobs:
    if only and only not in pid:
        continue
    outdir = d / "results"
    if list(outdir.rglob("*_model_0.cif")):
        log(f"SKIP {pid} (already complete)")
        manifest.append({"pair_id": pid, "status": "cached", "dir": str(d)})
        continue
    log(f"START {pid}")
    t0 = time.time()
    r = subprocess.run(
        [BOLTZ, "predict", str(y), "--out_dir", str(outdir),
         "--accelerator", "gpu", "--use_msa_server",
         "--recycling_steps", "3", "--sampling_steps", "100"],
        capture_output=True, text=True, timeout=1800)
    dt = time.time() - t0
    ok = r.returncode == 0 and bool(list(outdir.rglob("*_model_0.cif")))
    log(f"{'DONE' if ok else 'FAIL'} {pid} rc={r.returncode} {dt:.0f}s")
    if not ok:
        log(f"STDERR-TAIL {pid}: {r.stderr[-800:]}")
    manifest.append({"pair_id": pid, "status": "ok" if ok else "fail",
                     "rc": r.returncode, "seconds": round(dt, 1), "dir": str(d)})
    (PRED / "driver_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

log(f"driver finished: {sum(1 for m in manifest if m['status'] in ('ok','cached'))}/{len(jobs)} ok")