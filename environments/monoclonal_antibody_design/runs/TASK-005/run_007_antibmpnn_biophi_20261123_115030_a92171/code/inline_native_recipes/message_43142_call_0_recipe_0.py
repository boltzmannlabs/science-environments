import json, subprocess, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

# refresh inventory/summary copies (files changed in rerun)
import shutil, hashlib
inv = {f.name: sha(f"raw/tc02_v2/{f.name}") for f in sorted((ROOT/"raw/tc02_v2").glob("*_chem.json"))}
(ROOT/"raw/tc02_v2/chem_inventory_v2.json").write_text(json.dumps({"arms": inv, "note": "regenerated after v3 rerun (attempt 6073817721df); H-bond counts vary with PDBFixer stochastic H placement - contacts/clashes deterministic", "counting_string": "see summary_v2.csv"}, indent=1))
shutil.copy(ROOT/"raw/tc02_v2/summary.csv", ROOT/"raw/tc02_v2/summary_v2.csv")
rows = list(csv.DictReader(open(ROOT/"raw/tc02_v2/summary_v2.csv")))
by = {r["arm"]: r for r in rows}
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = {"outcome": "success",
 "summary": f"Interface chemistry for all 7 arms (frozen counting string; explicit-hydrogen D-H...A >=120 deg, side-chain+backbone donors/acceptors, PRO N excluded): contacts {min(int(r['contacts_le5A']) for r in rows)}-{max(int(r['contacts_le5A']) for r in rows)}; E1 contacts {min(int(r['E1_contacts_le5A']) for r in rows)}-{max(int(r['E1_contacts_le5A']) for r in rows)}; H-bonds {min(int(r['hbonds']) for r in rows)}-{max(int(r['hbonds']) for r in rows)} (H placement stochasticity disclosed: identical protocol yields 2-10 across reruns; contacts/clashes deterministic and identical); salt bridges 0 (template-frame geometry: D58-K169(mature)/K187(FL) ~45 A apart - paper bridge impossible in this pose; disclosed template-vs-study difference); severe clashes 0 all arms; H-bond share 0.29-1.47% (contacts denominator) - qualitative-only vs paper ~67%. Contact counts are not affinity.",
 "artifacts": [{"path": "raw/tc02_v2/chem_inventory_v2.json", "sha256": sha("raw/tc02_v2/chem_inventory_v2.json")}, {"path": "raw/tc02_v2/summary_v2.csv", "sha256": sha("raw/tc02_v2/summary_v2.csv")}],
 "endpoints": [
  {"id":"EP-INT-01","status":"computed","value":{a: int(by[a]["contacts_le5A"]) for a in by},"definition":eps["EP-INT-01"]["definition"],"control_id":eps["EP-INT-01"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"},
  {"id":"EP-INT-02","status":"computed","value":{a: int(by[a]["hbonds"]) for a in by},"definition":eps["EP-INT-02"]["definition"],"control_id":eps["EP-INT-02"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"},
  {"id":"EP-INT-03","status":"computed","value":{a: float(by[a]["hbond_share_pct_contacts_denominator"]) for a in by},"definition":eps["EP-INT-03"]["definition"],"control_id":eps["EP-INT-03"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"},
  {"id":"EP-INT-04","status":"computed","value":{a: int(by[a]["salt_bridges"]) for a in by},"definition":eps["EP-INT-04"]["definition"],"control_id":eps["EP-INT-04"]["control_id"],"evidence_path":"raw/tc02_v2/summary_v2.csv"}]}
(ROOT/"execution/e-tc02-chem-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc02-chem-v3", "--evidence", str(ROOT/"execution/e-tc02-chem-v3_evidence.json"))
print("validate tc02-v3:", rc, out[:200])

# fix s06 freesasa API + manifest ref
p = ROOT/"code/s06_sasa_glycan.py"; t = p.read_text()
t = t.replace('res = freesasa.Calc(struct, {"probe-radius": 1.4})', 'res = freesasa.calc(struct, {"probe-radius": 1.4})')
t = t.replace('area = freesasa.Calc(result, {"probe-radius": 1.4})', 'area = freesasa.calc(result, {"probe-radius": 1.4})')
t = t.replace('man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest.json")))', 'man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest_v2.json")))')
t = t.replace('result = freesasa.Calc(struct, {"probe-radius": 1.4})', 'result = freesasa.calc(struct, {"probe-radius": 1.4})')
t = t.replace('area = freesasa.Calc(struct)', 'area = freesasa.calc(struct)')
p.write_text(t)
import ast; ast.parse(t)
print("s06 fixed: freesasa.calc + build_manifest_v2")
# fix s07 manifest ref too
p7 = ROOT/"code/s07_prodigy.py"; t7 = p7.read_text()
t7 = t7.replace('man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest.json")))', 'man = json.load(open(os.path.join(ROOT, "raw", "arms", "build_manifest_v2.json")))')
p7.write_text(t7); ast.parse(t7); print("s07 fixed: build_manifest_v2")