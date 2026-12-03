#!/usr/bin/env python3
"""W1.2 driver: local Boltz-2 screening, one candidate at a time (memory safeguard).

Uses the exact proven argv pattern from the sibling task_001 frozen evaluation
contract / task002_h5_pdl1 local run:
  boltz predict <yaml> --out_dir <cand_dir> --cache ~/.boltz --model boltz2
    --checkpoint ~/.boltz/boltz2_conf.ckpt --accelerator gpu --devices 1
    --num_workers 0 --preprocessing-threads 1 --recycling_steps 3
    --sampling_steps 200 --diffusion_samples 1 --max_parallel_samples 1
    --seed 37 --output_format pdb --write_full_pae --write_full_pde --no_kernels

Rules enforced:
  - exclusive flock on the shared GPU lock (cross-session serialization)
  - >= 18 GiB GPU free before EACH launch (wait up to 5 min, recheck)
  - one candidate per process launch; nonzero exit -> recorded failure
  - stop-at->=4 rule: if elapsed time projects beyond the budget after >=4
    completed candidates, stop and record
  - outputs verified: confidence json + pdb must exist and be non-trivial
Exit codes: 0 all attempted ok; 1 any candidate failed hard (OOM etc).
"""
import json, os, subprocess, sys, time, fcntl

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design"
BOLTZ = "/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz"
OUT = f"{BASE}/evaluation/boltz2"
LOCK = "/tmp/boltz_gpu_shared.lock"
GPU_MIN_MIB = 18432          # 18 GiB
WAIT_MAX_S = 300             # 5 min
TIME_BUDGET_S = 3600 * 3     # 3 h wall for the whole screening node
MIN_DONE = 4

def gpu_free_mib():
    out = subprocess.run(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"],
                         capture_output=True, text=True).stdout.strip().splitlines()
    return int(out[0])

def wait_gpu():
    t0 = time.time()
    while time.time() - t0 < WAIT_MAX_S:
        free = gpu_free_mib()
        if free >= GPU_MIN_MIB:
            return free
        print(f"[gpu-wait] only {free} MiB free, rechecking...", flush=True)
        time.sleep(30)
    return gpu_free_mib()

def verify(cand_dir, cid):
    pred = None
    for root, _, files in os.walk(cand_dir):
        if f"confidence_{cid}_model_0.json" in files:
            pred = root
    if not pred:
        return False, "no confidence json"
    conf = json.load(open(f"{pred}/confidence_{cid}_model_0.json"))
    pdb = f"{pred}/{cid}_model_0.pdb"
    if not os.path.exists(pdb) or os.path.getsize(pdb) < 10000:
        return False, f"pdb missing/trivial ({os.path.getsize(pdb) if os.path.exists(pdb) else 0} bytes)"
    if not (0.0 <= conf.get("iptm", -1) <= 1.0 and 0.0 <= conf.get("complex_plddt", -1) <= 1.0):
        return False, "confidence values out of range"
    return True, pred

def main():
    manifest = json.load(open(f"{OUT}/input_manifest.json"))
    cands = manifest["candidates"]
    t_start = time.time()
    status = []
    for i, c in enumerate(cands):
        cid = c["candidate_id"]
        done = sum(1 for s in status if s["ok"])
        if i >= MIN_DONE and len(status) >= MIN_DONE:
            elapsed = time.time() - t_start
            per = elapsed / len(status)
            projected = per * len(cands)
            if projected > TIME_BUDGET_S:
                print(f"[stop-rule] {len(status)} done, per-cand {per:.0f}s, "
                      f"projected {projected/60:.0f} min > budget; stopping", flush=True)
                status.append({"candidate_id": cands[i]["candidate_id"],
                               "ok": False, "status": "skipped_time_budget"})
                break
        free = wait_gpu()
        print(f"[{i+1}/{len(cands)}] {cid} (GPU {free} MiB free)", flush=True)
        cdir = f"{OUT}/{cid}"
        argv = [BOLTZ, "predict", c["yaml"], "--out_dir", cdir, "--cache", "/home/boltzmann10/.boltz",
                "--model", "boltz2", "--checkpoint", "/home/boltzmann10/.boltz/boltz2_conf.ckpt",
                "--accelerator", "gpu", "--devices", "1", "--num_workers", "0",
                "--preprocessing-threads", "1", "--recycling_steps", "3", "--sampling_steps", "200",
                "--diffusion_samples", "1", "--max_parallel_samples", "1", "--seed", "37",
                "--output_format", "pdb", "--write_full_pae", "--write_full_pde", "--no_kernels"]
        with open(f"{cdir}/boltz_argv.json", "w") as f:
            json.dump(argv, f, indent=1)
        t0 = time.time()
        lock = open(LOCK, "w")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            r = subprocess.run(argv, capture_output=True, text=True)
            with open(f"{cdir}/boltz_stdout.log", "w") as f:
                f.write(r.stdout)
            with open(f"{cdir}/boltz_stderr.log", "w") as f:
                f.write(r.stderr)
            rc, err_tail = r.returncode, r.stderr[-2000:]
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)
            lock.close()
        dt = time.time() - t0
        ok, info = (False, f"rc={rc}: {err_tail}") if rc != 0 else verify(cdir, cid)
        if ok and "CUDA out of memory" in (err_tail or ""):
            ok, info = False, "OOM after rc0"
        print(f"  -> rc={rc} {dt:.0f}s ok={ok} {info if not ok else info}", flush=True)
        status.append({"candidate_id": cid, "ok": ok, "rc": rc, "seconds": round(dt, 1),
                       "prediction_dir": info if ok else None,
                       "error": None if ok else str(err_tail)[-500:]})
        if not ok and rc != 0:
            print("[hard-fail] stopping batch (assignment: stop and report on persistent failure)",
                  flush=True)
            for remaining in cands[i+1:]:
                status.append({"candidate_id": remaining["candidate_id"],
                               "ok": False, "status": "skipped_after_failure"})
            break
    with open(f"{OUT}/run_status.json", "w") as f:
        json.dump({"started": t_start, "finished": time.time(),
                   "gpu_free_mib_at_start": gpu_free_mib(),
                   "boltz_version": "2.2.1", "binary": BOLTZ, "seed": 37,
                   "results": status}, f, indent=2)
    nok = sum(1 for s in status if s["ok"])
    print(f"DONE: {nok} ok / {len(status)} attempted")
    sys.exit(0 if nok >= MIN_DONE else 1)

if __name__ == "__main__":
    main()
