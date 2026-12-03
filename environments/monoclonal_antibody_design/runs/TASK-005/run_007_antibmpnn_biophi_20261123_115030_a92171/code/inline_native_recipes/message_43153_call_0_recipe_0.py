import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
spec = json.load(open(ROOT/"execution/e-seq-quality-v3.json"))
spec["outputs"] = [{"path":"raw/seqq_v3/numbering.csv"}, {"path":"raw/seqq_v3/seq_quality.json"}, {"path":"raw/seqq_v3/liabilities.csv"}]
(ROOT/"execution/e-seq-quality-v3.json").write_text(json.dumps(spec, indent=1))
p = ROOT/"code/s10_seq_quality.py"; t = p.read_text()
t = t.replace('OUT = ROOT/"raw/seqq_v2"', 'OUT = ROOT/"raw/seqq_v3"')
t = t.replace("raw/seqq_v2/", "raw/seqq_v3/")
p.write_text(t)
import ast; ast.parse(t); print("s10 -> seqq_v3")
rc, out = run("replace-stage", "--stage", "e-seq-quality-v2", "--file", str(ROOT/"execution/e-seq-quality-v3.json"), "--reason", "Diagnosis: temp FASTA written to pre-rename raw/seqq/ path (task-local bug; exit 1, no scientific output). Compatibility: same workflow/operation/dependencies/required endpoints; script fixed and outputs versioned to raw/seqq_v3/.")
print("replace:", rc, out[:200])
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])