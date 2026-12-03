#!/usr/bin/env python
"""ABB2 rank-0 unrefined predictions for the SAME frozen panel (native first).
Wraps the byte-exact Task15 wrapper; clean env; no antigen."""
import json, shutil, subprocess, os, time
from pathlib import Path

N = Path(__file__).resolve().parents[2]
WRAPPER = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/src/code/run_abb2_lib.py")
import hashlib
hashlib_sha = hashlib.sha256(WRAPPER.read_bytes()).hexdigest()
assert hashlib_sha == "969ccde79e425170f91555d5b1c6e9df8b1f6d926682e0ffdcce8ff25a45d5e9"
panel = json.loads((N / "results/panel_phase.json").read_text())["panel"]
seqs = {it["candidate_id"]: {"vh": it["vh"], "vl": it["vl"]} for it in panel}
bridge = N / "src/inputs/abb2_selected_sequences.json"
bridge.write_text(json.dumps(seqs, indent=2))
# wrapper reads raw/selected_sequences_r1.json relative to root and writes raw/structures/abb2
root = N / "src"
(root / "raw").mkdir(exist_ok=True)
shutil.copy2(bridge, root / "raw/selected_sequences_r1.json")
code = ("import sys;sys.path.insert(0,'%s');import run_abb2_lib as lib;lib.run('%s')" % (str(WRAPPER.parent), str(root)))
env = os.environ.copy()
for k in ("PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV", "HF_HUB_OFFLINE", "TRANSFORMERS_OFFLINE"):
    env.pop(k, None)
t0 = time.time()
r = subprocess.run(["/home/boltzmann10/anaconda3/envs/rl_structure/bin/python", "-c", code],
                   env=env, cwd=str(root), capture_output=True, text=True)
(N / "src/logs/abb2_predict.log").write_text(r.stdout + "\n--- STDERR ---\n" + r.stderr)
made = sorted((root / "raw/structures/abb2").glob("*.pdb"))
print("rc", r.returncode, "elapsed", round(time.time() - t0, 1), "structures", len(made))
print(r.stdout[-1200:])
if r.returncode != 0 or len(made) != len(panel):
    raise SystemExit(2)
# copy to canonical results location
out = N / "results/raw/abb2_structures"; out.mkdir(parents=True, exist_ok=True)
for p in made:
    shutil.copy2(p, out / p.name)
json.dump({"predictor": "ABB2 rank0 unrefined", "wrapper_sha256": hashlib_sha,
           "n": len(made), "names": [p.name for p in made]}, open(N / "results/raw/abb2_predict_meta.json", "w"), indent=2)
print("ABB2 DONE", len(made))
