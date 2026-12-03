from sci_tools import read_file
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
for p in [N+"/ledger_scope_amendment.json",N+"/AGENTS.md","/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/prompt-current.txt"]:
    r=read_file(p); print("\n=====",p,"lines",r.get("total_lines"),"=====\n",r["content"][:20000])