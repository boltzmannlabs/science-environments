from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# CTRL command runs only hcdr3_1shot.yaml but declares 4 outputs; scheduler would not produce all 4.
# Therefore do NOT schedule it. Instead record the actual manual execution as evidence via direct DB-free path:
# check if there is a 'record' subcommand for manual execution
print(terminal("python3 %s --help 2>&1 | grep -i 'record\\|manual\\|complete'"%L)["output"])
print(terminal("grep -n 'manual' %s | grep -i 'complete\\|validate\\|state' | head -20"%L)["output"])