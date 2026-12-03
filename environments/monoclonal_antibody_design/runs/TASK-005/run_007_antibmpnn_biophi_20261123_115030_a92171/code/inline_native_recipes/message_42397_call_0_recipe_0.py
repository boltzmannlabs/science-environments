import json, subprocess, ast
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
plan = json.load(open(ROOT/"execution/plan.json"))

# ---- e-tc02-chem -> v2 with versioned outputs ----
rc, out = run("block", "--stage", "e-tc02-chem", "--reason", "First attempt used an incomplete donor/acceptor table (side-chain only, heavy-atom angle proxy): H-bonds were systematically 0 for all 7 arms, which is physically inconsistent with the measured 74 polar-polar pairs <=3.5 A at the CTRL-REF interface (verified by direct atom inspection). Replacement uses explicit PDBFixer hydrogens, D-H...A angle at the H vertex >=120 deg, and side-chain+backbone donors/acceptors (PRO N excluded); counting string updated accordingly. Contacts/clash columns of the first attempt are unaffected by the H-bond fix.")
print("block tc02:", rc, out[:150])
old = next(s for s in plan["stages"] if s["id"] == "e-tc02-chem")
new = json.loads(json.dumps(old)); new["id"] = "e-tc02-chem-v2"; new["version"] = "s05_interface_chem.py v2 (explicit-H hbonds; backbone donors/acceptors; v2 manifest)"
new["outputs"] = [{"path": "raw/tc02_v2/<ARM>_chem.json"}, {"path": "raw/tc02_v2/summary.csv"}]
new["parameters"]["counting_string"] = "contacts: Fv(A,B)-antigen(C) heavy-atom pairs <=5.0 A; hbonds: D-A <=3.5 A, H-A <=3.5 A, D-H-A angle >=120 deg with explicit PDBFixer hydrogens; donors/acceptors include side-chain and backbone amide N / carbonyl O (PRO N excluded); salt bridges <=4.0 A charged pairs (antigen-directed subset); clashes severe <2 A / soft 2-3.5 A; E1 subset = mature 202,209,236,238,239,241,242,246,274-281"
(ROOT/"execution/e-tc02-chem-v2.json").write_text(json.dumps(new, indent=1))
# update script OUT dir
p = ROOT/"code/s05_interface_chem.py"; t = p.read_text()
t = t.replace('OUT = os.path.join(ROOT, "raw", "tc02"); os.makedirs(OUT, exist_ok=True)', 'OUT = os.path.join(ROOT, "raw", "tc02_v2"); os.makedirs(OUT, exist_ok=True)')
p.write_text(t); ast.parse(t)
rc, out = run("replace-stage", "--stage", "e-tc02-chem", "--file", str(ROOT/"execution/e-tc02-chem-v2.json"), "--reason", "Diagnosis: first-attempt H-bond definition defect (0 hbonds on all arms inconsistent with 74 polar pairs <=3.5 A). Compatibility: same workflow/operation/dependencies/endpoints; contacts/salt-bridge/clash definitions unchanged; H-bond definition corrected to explicit-H geometry with standard backbone donors/acceptors; versioned output directory raw/tc02_v2.")
print("replace tc02:", rc, out[:200])

# ---- e-seq-quality -> v2 ----
old = next(s for s in plan["stages"] if s["id"] == "e-seq-quality")
new = json.loads(json.dumps(old)); new["id"] = "e-seq-quality-v2"; new["version"] = "s10_seq_quality.py v1 (anarcii IMGT + liabilities; humanness labeled non-coverage)"
new["outputs"] = [{"path": "raw/seqq_v2/numbering.csv"}, {"path": "raw/seqq_v2/liabilities.csv"}, {"path": "raw/seqq_v2/seq_quality.json"}]
(ROOT/"execution/e-seq-quality-v2.json").write_text(json.dumps(new, indent=1))
p = ROOT/"code/s10_seq_quality.py"; t = p.read_text()
t = t.replace('OUT = ROOT/"raw/seqq"; OUT.mkdir(parents=True, exist_ok=True)', 'OUT = ROOT/"raw/seqq_v2"; OUT.mkdir(parents=True, exist_ok=True)')
p.write_text(t); ast.parse(t)
rc, out = run("replace-stage", "--stage", "e-seq-quality", "--file", str(ROOT/"execution/e-seq-quality-v2.json"), "--reason", "Diagnosis: stage script code/s10_seq_quality.py did not exist when the scheduler launched (exit 2: file not found) - a MAIN scheduling error, no scientific output produced. Compatibility: same workflow/operation/dependencies/endpoints; script now present (anarcii IMGT numbering, liability panel, mask assertion, humanness labeled non-coverage); versioned output directory raw/seqq_v2.")
print("replace seqq:", rc, out[:200])

rc, out = run("schedule", "--max-local", "2", "--cpu", "4", "--ram-mb", "6144", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:500])