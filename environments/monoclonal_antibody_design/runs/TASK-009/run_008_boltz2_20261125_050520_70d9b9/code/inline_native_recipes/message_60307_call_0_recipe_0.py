import json
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/research/"
for fn in ["final_return.json","tool_shortlist.json","tool_shortlist_return.json","tool_discovery_handoff.json","leaf_returns/monoclonal-benchmark-analyst.json","leaf_returns/monoclonal-benchmark-analyst_return.json","tool_shortlist_trem2_scfv.json"]:
    d=json.load(open(base+fn))
    print("\n==",fn)
    print(json.dumps(d,indent=1)[:2500])
