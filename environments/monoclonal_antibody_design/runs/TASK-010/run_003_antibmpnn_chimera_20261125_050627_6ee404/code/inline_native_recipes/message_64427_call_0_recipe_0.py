from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
NR=f"{ROOT}/single_target_4g6j_20261126T072534Z"
H=f"{NR}/research_handoffs"
# Get precise generation/test params from findings evidence
for fn,a,b in [("scout_generation_tools.json","scout.gen.004","scout.gen.005"),("workflow_options.json","wf.3","wf.6"),("benchmark_protocol.json","bench.10","bench.3")]:
    d=json.load(open(f"{H}/{fn}"))
    for f in d.get("findings",[]):
        if f.get("finding_id") in (a,b):
            print("="*20,f["finding_id"])
            print(json.dumps(f,indent=2)[:3500])
