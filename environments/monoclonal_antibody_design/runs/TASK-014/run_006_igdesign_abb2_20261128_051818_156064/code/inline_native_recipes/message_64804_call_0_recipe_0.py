from sci_tools import terminal
EXP="/home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
r=terminal("python3 %s --home /home/boltzmann10/.sci --session-id 20261128_051818_156064 --output %s/research/tool_catalog.json"%(EXP,R))
print(r["output"][:6000], "rc",r["exit_code"])