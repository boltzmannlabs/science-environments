import hashlib, json, re, csv
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
R1 = B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
SRC = B / "src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"

rj = json.load(open(R1 / "run.json"))
rj["evidence"]["evaluation_revision_v2"]["bundle_structures"] = "@results/trem2_results/structures"
rj["evidence"]["evaluation_revision_v2"]["bundle_structures_note"] = "v2 PDB names (*_scFv_TREM2_boltz2_v2.pdb); v1 names preserved only in excluded_wrong_input_v1/"
json.dump(rj, open(R1 / "run.json", "w"), indent=1)

# re-pin yaml scientific hash after run.json edit
sha_run = hashlib.sha256((R1 / "run.json").read_bytes()).hexdigest()
yml = SRC / "run.yaml"
txt = yml.read_text()
txt = re.sub(r"sha256: [0-9a-f]{64}(?=\n\s+agent_settings)", "sha256: " + sha_run, txt, count=1)
yml.write_text(txt)

# refresh inventory rows for run.json + run.yaml + observable_events
INV = SRC / "inputs/execution_records/run_files.csv"
rows = list(csv.DictReader(open(INV)))
cols = list(rows[0].keys())
for r_ in rows:
    v = r_["path"].strip()
    t = (B / "results" / v[9:]) if v.startswith("@results/") else (SRC / v if not v.startswith(("src/", "results/", "configs/", "benchmark/")) else B / v)
    if t.is_file() and "poller_v2" not in t.name:
        r_["bytes"] = str(t.stat().st_size)
        r_["sha256"] = hashlib.sha256(t.read_bytes()).hexdigest()
with open(INV, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

import subprocess
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python",
                    "/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/audit_task9.py"],
                   capture_output=True, text=True, cwd=str(B))
fails = [json.loads(ln) for ln in r.stdout.splitlines() if ln.strip().startswith("{") and '"passed": false' in ln]
print("audit fails:", len(fails))
for fd in fails: print(json.dumps(fd)[:300])
