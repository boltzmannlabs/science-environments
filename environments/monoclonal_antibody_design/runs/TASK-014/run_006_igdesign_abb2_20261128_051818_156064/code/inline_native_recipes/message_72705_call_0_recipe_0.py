from sci_tools import terminal
import shutil,os,json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
shutil.copy2(N+"/src/results/armA_selection.json",N+"/results/armA_selection.json")
for f in ["armA_reselect.py","freeze_panel.py"]:
    p=N+"/src/code/"+f;s=open(p).read()
    s=s.replace('N = Path(__file__).resolve().parents[1]','N = Path(__file__).resolve().parents[2]')
    open(p,"w").write(s)
print(terminal("cd %s && python3 src/code/freeze_panel.py"%N)["output"][:600])
d=json.load(open(N+"/results/panel_phase.json"))
from collections import Counter
print("counts",d["counts"],Counter(x["arm"] for x in d["panel"]))