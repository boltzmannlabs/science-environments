import json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ct = json.load(open(ROOT/"inputs/controls.json"))
lib = {}
name=None
for l in open(ROOT/"inputs/candidate_library.fasta"):
    if l.startswith(">"): name=l[1:].split()[0]; lib[name]=""
    else: lib[name]+=l.strip()
ag = open(ROOT/"raw/tc01/ctrl_s1_input.txt").read().strip().split(":")[2]
inputs = {"CTRL-MUT1": f'{ct["CTRL-MUT1"]["VH"]}:{ct["CTRL-MUT1"]["VL"]}:{ag}'}
for cid in ["G3BP-F1-02","G3BP-F1-15","G3BP-F1-33","G3BP-F1-34","G3BP-F1-37"]:
    inputs[cid] = f'{lib[cid+"_VH"]}:{lib[cid+"_VL"]}:{ag}'
json.dump({"format":"colon-joined VH:VL:antigen(mature 1-567)","antigen_len":len(ag),"inputs":inputs}, open(ROOT/"raw/tc01/tc01_remaining_inputs.json","w"), indent=1)
for k,v in inputs.items(): print(k, len(v), set(v)<=set("ACDEFGHIKLMNPQRSTVWY:"))
Path("/tmp/tc01_next.txt").write_text(inputs["CTRL-MUT1"])
print("CTRL-MUT1 input saved for submission")