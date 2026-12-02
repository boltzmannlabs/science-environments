from sci_tools import terminal
import os
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/src/code/freeze_panel.py";s=open(p).read()
s=s.replace('N = Path(__file__).resolve().parents[1]','N = Path(__file__).resolve().parents[2]')
s=s.replace('N.parent / "results/armA_selection.json"','N / "results/armA_selection.json"').replace('N.parent / "results/raw/armB_samples.csv"','N / "results/raw/armB_samples.csv"').replace('N.parent / "results/panel_phase.json"','N / "results/panel_phase.json"')
open(p,"w").write(s)
print(terminal("cd %s && python3 src/code/freeze_panel.py"%N)["output"][:1000])
import json
from collections import Counter
d=json.load(open(N+"/results/panel_phase.json"))
print("counts",d["counts"])
print(Counter(x["arm"] for x in d["panel"]))