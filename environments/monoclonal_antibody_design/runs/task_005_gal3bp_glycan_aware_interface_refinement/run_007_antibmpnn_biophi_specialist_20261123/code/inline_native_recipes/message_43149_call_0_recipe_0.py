import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
import sqlite3
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
for sid in ("e-tc03-sasa", "e-seq-quality-v2"):
    spec = json.loads(db.execute("SELECT spec FROM stages WHERE id=?", (sid,)).fetchone()[0])
    spec["id"] = sid.replace("e-tc03-sasa","e-tc03-sasa-v2").replace("e-seq-quality-v2","e-seq-quality-v3")
    # versioned outputs
    if sid == "e-tc03-sasa":
        spec["outputs"] = [{"path":"raw/tc03_v2/summary.csv"}, {"path":"raw/tc03_v2/sasa_inventory.json"}]
        spec["version"] = "s06_sasa_glycan.py v2 (freesasa.calc API; build_manifest_v2)"
    else:
        spec["outputs"] = [{"path":"raw/seqq_v2/numbering.csv"}, {"path":"raw/seqq_v2/seq_quality.json"}, {"path":"raw/seqq_v2/liabilities.csv"}]
        spec["version"] = "s10_seq_quality.py v2 (temp-path fix to seqq_v2)"
    (ROOT/f"execution/{spec['id']}.json").write_text(json.dumps(spec, indent=1))
    rc, out = run("replace-stage", "--stage", sid, "--file", str(ROOT/f"execution/{spec['id']}.json"),
                  "--reason", "Diagnosis: " + ("freesasa API error (module exposes calc, not Calc) - a code defect, no scientific output produced; script fixed (also build_manifest_v2 reference)." if sid=="e-tc03-sasa" else "temp FASTA written to pre-rename raw/seqq/ path that no longer exists - task-local path bug, no scientific output; script fixed to write under raw/seqq_v2/.") + " Compatibility: same workflow/operation/dependencies/required endpoints; versioned outputs.")
    print(spec["id"], "replace:", rc, out[:200])
db.close()
import os
os.makedirs(ROOT/"raw/tc03_v2", exist_ok=True); os.makedirs(ROOT/"raw/seqq_v2", exist_ok=True)
# s06 OUT dir -> tc03_v2
p = ROOT/"code/s06_sasa_glycan.py"; t = p.read_text()
t = t.replace('OUT = os.path.join(ROOT, "raw", "tc03"); os.makedirs(OUT, exist_ok=True)', 'OUT = os.path.join(ROOT, "raw", "tc03_v2"); os.makedirs(OUT, exist_ok=True)')
p.write_text(t)
rc, out = run("schedule", "--max-local", "2", "--cpu", "4", "--ram-mb", "6144", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:400])