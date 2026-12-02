from pathlib import Path
import subprocess, json, ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s06_sasa_glycan.py"; t = p.read_text()
t = t.replace('''def sasa_residues(pdb_lines_or_path):
    # freesasa per-residue SASA via result.residueAreas
    import tempfile
    path = pdb_lines_or_path if isinstance(pdb_lines_or_path, str) else None
    if path is None:
        raise ValueError
    struct = freesasa.Structure(path)
    res = freesasa.calc(struct, {"probe-radius": 1.4})
    out = {}
    for chain, residues in res.residueAreas().items():
        for rnum, r in residues.items():
            out[(chain, int(rnum))] = r.total
    return out''',
'''from freesasa import Parameters
_PARAMS = Parameters()
_PARAMS.setProbeRadius(1.4)   # freesasa default probe radius; made explicit per frozen convention

def sasa_residues(path):
    struct = freesasa.Structure(path)
    res = freesasa.calc(struct, _PARAMS)
    out = {}
    for chain, residues in res.residueAreas().items():
        for rnum, r in residues.items():
            out[(chain, int(rnum))] = r.total
    return out''')
# remove leftover lines referencing the old dead code above sasa_protein_only block
t = t.replace('''# compute protein-only E1 sasa from the reference complex
sasa_protein_only = None
try:
    result = freesasa.Structure(REF)
    area = freesasa.calc(result, {"probe-radius": 1.4})
    # per-residue sasa via classifier not directly exposed; use total for record
    sasa_protein_only = {"note": "computed per-conformer at TC-03 stage with same freesasa settings; E1 window mature 202-281"}
except Exception as e:
    sasa_protein_only = {"error": str(e)}''', '''# protein-only E1 SASA computed per arm in the main loop below''')
p.write_text(t); ast.parse(t); print("s06: Parameters-object API fix")

# replace failed stage with versioned outputs (v3)
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
spec = json.load(open(ROOT/"execution/e-tc03-sasa-v2.json"))
spec["id"] = "e-tc03-sasa-v3"
spec["outputs"] = [{"path":"raw/tc03_v3/summary.csv"}, {"path":"raw/tc03_v3/sasa_inventory.json"}]
spec["version"] = "s06_sasa_glycan.py v3 (freesasa Parameters-object API; default probe 1.4 explicit)"
(ROOT/"execution/e-tc03-sasa-v3.json").write_text(json.dumps(spec, indent=1))
t = p.read_text()
t = t.replace('OUT = os.path.join(ROOT, "raw", "tc03_v2")', 'OUT = os.path.join(ROOT, "raw", "tc03_v3")')
p.write_text(t)
rc, out = run("replace-stage", "--stage", "e-tc03-sasa-v2", "--file", str(ROOT/"execution/e-tc03-sasa-v3.json"), "--reason", "Diagnosis: freesasa.calc() requires a Parameters object, not a dict (second API defect; first attempt also produced no scientific output). Same workflow/operation/dependencies/required endpoints and identical convention (probe 1.4 default made explicit); outputs versioned to raw/tc03_v3/.")
print("replace:", rc, out[:200])
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])