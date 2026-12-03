from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
CAT="/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
print(terminal(f"python3 /home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py --home /home/boltzmann10/.sci --boltzmann-catalog {CAT} --output {RUN}/research/tool_catalog.json 2>&1 | python3 -c 'import sys,json; d=json.load(sys.stdin); print(json.dumps(d[\"discovery_sources\"],indent=1))'")["output"])
