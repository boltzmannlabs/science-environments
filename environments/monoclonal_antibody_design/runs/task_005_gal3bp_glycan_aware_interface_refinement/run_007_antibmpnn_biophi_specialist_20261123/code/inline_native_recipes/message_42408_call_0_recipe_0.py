import json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
REF="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
res={}
for l in open(REF):
    if l.startswith("ATOM") and l[21]=="C": res[int(l[22:26])]=l[17:20].strip()
ag="".join(AA3[res[i]] for i in sorted(res))
ct=json.load(open(ROOT/"inputs/controls.json"))
vh, vl = ct["CTRL-REF"]["VH"], ct["CTRL-REF"]["VL"]
inp = f"{vh}:{vl}:{ag}"
print("antigen len:", len(ag), "full input len:", len(inp), "alphabet ok:", set(inp) <= set("ACDEFGHIKLMNPQRSTVWY:"))
(ROOT/"raw/tc01/ctrl_s1_input.txt").write_text(inp)
print("saved to raw/tc01/ctrl_s1_input.txt")
print("antigen first 60:", ag[:60])
print("antigen last 60:", ag[-60:])