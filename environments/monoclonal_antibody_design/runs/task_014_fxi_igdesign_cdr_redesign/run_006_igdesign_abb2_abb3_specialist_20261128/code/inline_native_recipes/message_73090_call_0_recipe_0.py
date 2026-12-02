from sci_tools import terminal
import json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
d=json.load(open(N+"/results/scrmsd_abb2_and_prior.json"))
nb=d["abb2_panel"]["phase_native"]["row"]["fv"]
wins=[(k,v) for k,v in d["abb2_panel"].items() if k!="phase_native" and v["row"]["fv"]<nb]
print("ABB2 winners vs native",len(wins))
for k,v in sorted(wins,key=lambda x:x[1]["row"]["fv"])[:8]: print(k,v["arm"],"fv",round(v["row"]["fv"],4),"hcdr3",round(v["row"]["hcdr3"],4))
print("prior ABB3 rescored native",d["prior_abb3_rescored"].get("t014sub_reference",{}).get("row",{}).get("fv"))
# count audit: armB distinct and exclusions
import csv
rows=list(csv.DictReader(open(N+"/results/raw/armB_samples.csv")))
print("armB draws",len(rows),"distinct hcdr3",len(set(r["hcdr3"] for r in rows)))
panel=json.load(open(N+"/results/panel_phase.json"))["panel"]
print("armB selected",len([x for x in panel if x["arm"]=="ALT_B_PARENTAWARE"]))