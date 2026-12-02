import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()

# schedule ready local CPU stages: e-tc02-chem, e-tc03-sasa, e-tc05-prodigy (depend on e-build-arms-v2 via remap)
rc, out = run("schedule", "--max-local", "2", "--cpu", "4", "--ram-mb", "6144", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:500])

# Build CTRL-S1 / TC-01 input strings
nm = json.load(open(ROOT/"inputs/numbering_map.json")); ct = json.load(open(ROOT/"inputs/controls.json"))
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
REF="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
res={}
for l in open(REF):
    if l.startswith("ATOM") and l[21]=="C": res[int(l[22:26])]=l[17:20].strip()
ag="".join(AA3[res[i]] for i in sorted(res)); assert len(ag)==567
inputs = {"CTRL-REF": f'{ct["CTRL-REF"]["VH"]}:{ct["CTRL-REF"]["VL"]}:{ag}'}
(ROOT/"raw/tc01").mkdir(parents=True, exist_ok=True)
json.dump({"format":"colon-joined VH:VL:antigen(mature 1-567)","antigen_length":567,"e1_mature":[202,281],"inputs":inputs}, open(ROOT/"raw/tc01/tc01_inputs.json","w"), indent=1)
print("CTRL-REF input len", len(inputs["CTRL-REF"]), "| VH", len(ct["CTRL-REF"]["VH"]), "VL", len(ct["CTRL-REF"]["VL"]), "AG", len(ag))
print(inputs["CTRL-REF"][:60], "...", inputs["CTRL-REF"][-30:])