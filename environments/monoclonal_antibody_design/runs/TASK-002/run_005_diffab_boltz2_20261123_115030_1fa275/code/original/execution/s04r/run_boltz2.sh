#!/bin/bash
# S04R: local Boltz-2 screening for 16 candidates + parent control.
# The ledger scheduler holds the shared GPU stage lock for this stage; this driver
# only checks free VRAM before each launch (>= 18 GiB) and does NOT re-acquire the lock.
set -uo pipefail
TASK_ROOT="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent"
BOLTZ="/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz"
OUT="$TASK_ROOT/execution/S04R"
mkdir -p "$OUT/out"
unset PYTHONPATH PYTHONHOME

gpu_free() { nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits | head -1; }

status="$OUT/out/run_status.json"
python3 - "$TASK_ROOT" "$OUT" <<'PYEOF'
import json, os, subprocess, sys, time
TASK_ROOT, OUT = sys.argv[1], sys.argv[2]
BOLTZ = "/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz"
man = json.load(open(f"{OUT}/input_manifest.json"))
results = []
t0 = time.time()
for i, c in enumerate(man["candidates"]):
    cid = c["name"]
    cdir = f"{OUT}/out/{cid}"
    os.makedirs(cdir, exist_ok=True)
    free = int(subprocess.run(["nvidia-smi","--query-gpu=memory.free","--format=csv,noheader,nounits"],
                              capture_output=True,text=True).stdout.strip().splitlines()[0])
    if free < 18432:
        for rem in man["candidates"][i:]:
            results.append({"name": rem["name"], "ok": False, "status": "vram_wait"})
        break
    argv = [BOLTZ, "predict", c["yaml"], "--out_dir", cdir, "--cache", "/home/boltzmann10/.boltz",
            "--model", "boltz2", "--checkpoint", "/home/boltzmann10/.boltz/boltz2_conf.ckpt",
            "--accelerator", "gpu", "--devices", "1", "--num_workers", "0",
            "--preprocessing-threads", "1", "--recycling_steps", "3", "--sampling_steps", "200",
            "--diffusion_samples", "1", "--max_parallel_samples", "1", "--seed", "37",
            "--output_format", "pdb", "--write_full_pae", "--write_full_pde", "--no_kernels"]
    json.dump(argv, open(f"{cdir}/boltz_argv.json","w"), indent=1)
    s = time.time()
    r = subprocess.run(argv, capture_output=True, text=True)
    open(f"{cdir}/boltz_stdout.log","w").write(r.stdout)
    open(f"{cdir}/boltz_stderr.log","w").write(r.stderr)
    ok, info = False, f"rc={r.returncode}: {r.stderr[-400:]}"
    if r.returncode == 0:
        pred = None
        for root, _, files in os.walk(cdir):
            if f"confidence_{cid}_model_0.json" in files:
                pred = root
        if pred:
            conf = json.load(open(f"{pred}/confidence_{cid}_model_0.json"))
            pdb = f"{pred}/{cid}_model_0.pdb"
            if os.path.exists(pdb) and os.path.getsize(pdb) > 10000 and \
               0.0 <= conf.get("iptm", -1) <= 1.0 and 0.0 <= conf.get("complex_plddt", -1) <= 1.0:
                ok, info = True, pred
            else:
                ok, info = False, "outputs incomplete/out-of-range"
        else:
            ok, info = False, "no confidence json"
    print(f"[{i+1}/{len(man['candidates'])}] {cid} rc={r.returncode} {time.time()-s:.0f}s ok={ok}", flush=True)
    results.append({"name": cid, "ok": ok, "rc": r.returncode, "seconds": round(time.time()-s,1),
                    "prediction_dir": info if ok else None,
                    "error": None if ok else str(info)[-500:]})
json.dump({"started": t0, "finished": time.time(),
           "boltz_version": "2.2.1", "seed": 37, "results": results},
          open(f"{OUT}/out/run_status.json","w"), indent=2)
n_ok = sum(1 for s in results if s["ok"])
print(f"DONE ok={n_ok}/{len(results)}")
PYEOF
RC=$?
# archive all prediction dirs
cd "$OUT/out" && tar czf predictions.tar.gz */ 2>/dev/null
exit $RC
