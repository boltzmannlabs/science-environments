from sci_tools import terminal, read_file
import json, os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for rid in ["sa-0-961325c7","sa-1-b140e119","sa-0-d28d9bf3","sa-2-c2c9101f","sa-0-8b83da6c"]:
    p="/home/boltzmann10/.sci/subagent-runs/%s.json"%rid
    d=json.load(open(p))
    print("\n=====",rid, "keys:", list(d.keys()))
    # find summary/result containing findings
    for k in ["final","result","summary","output","response"]:
        if k in d:
            print(k, "TYPE", type(d[k]).__name__, "len", len(str(d[k])))
            print(str(d[k])[:1500])