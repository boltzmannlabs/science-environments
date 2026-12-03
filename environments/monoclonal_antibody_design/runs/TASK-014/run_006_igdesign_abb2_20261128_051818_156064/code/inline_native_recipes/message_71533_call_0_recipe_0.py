import json,os
P="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/verified-original-five-returns.json"
d=json.load(open(P))
r=d["records"][1]
print(repr(r["summary"][:400]))
print("...tail",repr(r["summary"][-400:]))
# find first { or [ position
for i,ch in enumerate(r["summary"]):
    if ch in "[{":
        print("first json at",i,repr(r["summary"][i:i+200]));break