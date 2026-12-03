from sci_tools import terminal
r = terminal("grep -n 'no_native_result_review_after_current_stage_validation\\|def closure\\|def routing\\|review_after\\|result_review' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py", timeout=30)
print(r["output"][:3000])
