from sci_tools import terminal
C="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py"
r=terminal(f"grep -n 'controller_disabled\\|enabled\\|read_only\\|def main' {C} | head -30")
print(r["output"])
