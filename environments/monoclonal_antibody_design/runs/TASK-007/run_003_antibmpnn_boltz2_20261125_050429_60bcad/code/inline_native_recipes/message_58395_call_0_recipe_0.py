from sci_tools import terminal
C="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py"
r=terminal(f"grep -n 'complete\\|ack\\|marker\\|continuation\\|sent\\|stop' {C} | head -60")
print(r["output"][:5000])
