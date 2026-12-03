from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
for cmd in ["status","inspect","ready","check-complete","reconcile"]:
    out=terminal("python3 %s --root %s %s"%(L,R,cmd))
    print("=== ",cmd," rc",out["exit_code"]," ===\n",out["output"][:14000])
print("=== files in prior task14 runs ===")
print(terminal("find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/{src,results}/task_014_fxi_igdesign_cdr_redesign -type f -printf '%%p %%s\\n' | sort")["output"][:20000])