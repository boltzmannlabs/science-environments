from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for cmd in ["reconcile","status"]:
    o=terminal("python3 %s --root %s %s"%(L,R,cmd))
    print(cmd,o["output"][:3000])