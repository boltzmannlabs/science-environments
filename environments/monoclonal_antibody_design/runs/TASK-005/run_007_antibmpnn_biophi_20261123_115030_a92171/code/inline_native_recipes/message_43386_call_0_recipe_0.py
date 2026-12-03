from pathlib import Path
import ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s07_prodigy.py"; t = p.read_text()
old = '''    dg = re.search(r"ΔG\\s*=\\s*([-+]?\\d+\\.?\\d*)\\s*kcal/mol", txt) or re.search(r"dg\\s*=\\s*([-+]?\\d+\\.?\\d*)", txt, re.I)
    val = float(dg.group(1)) if dg else None
    rows.append([arm, val, ver, f"raw/tc05/{arm}_prodigy.txt"])'''
new = '''    dg = re.search(r"Predicted binding affinity \\(kcal\\.mol-1\\):\\s*([-+]?\\d+\\.?\\d*)", txt)
    kd = re.search(r"Predicted dissociation constant \\(M\\) at 25\\.0[^:]*:\\s*([0-9.e\\-+]+)", txt)
    nc = re.search(r"No\\. of intermolecular contacts:\\s*(\\d+)", txt)
    val = float(dg.group(1)) if dg else None
    rows.append([arm, val, float(kd.group(1)) if kd else None, int(nc.group(1)) if nc else None, ver])'''
assert old in t, "regex block not found"
t = t.replace(old, new)
t = t.replace('''    w = csv.writer(f); w.writerow(["arm","prodigy_dG_kcal_mol","version","raw"]); w.writerows(rows)''',
'''    w = csv.writer(f); w.writerow(["arm","prodigy_dG_kcal_mol","predicted_KD_M_at_25C","intermolecular_contacts","version"]); w.writerows(rows)
import hashlib, os
inv = {"arms": {f"{a}_prodigy.txt": hashlib.sha256(open(os.path.join(OUT, f"{a}_prodigy.txt"), "rb").read()).hexdigest() for a, *_ in rows}, "summary": "summary.csv"}
json.dump(inv, open(os.path.join(OUT, "prodigy_inventory.json"), "w"), indent=1)''')
p.write_text(t); ast.parse(t); print("s07 regex + inventory fixed")
import subprocess, json, sqlite3
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
rc, out = run("block", "--stage", "e-tc05-prodigy-v2", "--reason", "v2 rerun regenerated identical raw Prodigy outputs (deterministic; values unchanged: CTRL-REF -17.2, CTRL-MUT1 -17.4) but the in-script regex still failed (summary.csv nulls) and the inventory file was not produced by the script. Script now fixed (correct CLI output format + inventory writer); outputs versioned v3.")
print("block:", rc, out[:150])
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc05-prodigy-v2'").fetchone()[0]); db.close()
spec["id"] = "e-tc05-prodigy-v3"
spec["outputs"] = [{"path":"raw/tc05_v3/prodigy_inventory.json"}, {"path":"raw/tc05_v3/summary.csv"}]
spec["version"] = "s07_prodigy.py v3 (correct Prodigy CLI output regex + inventory writer; versioned dir)"
(ROOT/"execution/e-tc05-prodigy-v3.json").write_text(json.dumps(spec, indent=1))
t = t.replace('OUT = os.path.join(ROOT, "raw", "tc05"); os.makedirs(OUT, exist_ok=True)', 'OUT = os.path.join(ROOT, "raw", "tc05_v3"); os.makedirs(OUT, exist_ok=True)')
p.write_text(t); ast.parse(t)
rc, out = run("replace-stage", "--stage", "e-tc05-prodigy-v2", "--file", str(ROOT/"execution/e-tc05-prodigy-v3.json"), "--reason", "Diagnosis: in-script regex mismatch with the actual Prodigy CLI format (nulls) though raw outputs were valid and deterministic. Fix: correct regex (affinity/KD/contacts lines) + inventory writer; outputs versioned to raw/tc05_v3/. Same tool, settings, structure set, endpoints.")
print("replace:", rc, out[:200])
rc, out = run("schedule", "--max-local", "1", "--cpu", "1", "--ram-mb", "1024", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:250])