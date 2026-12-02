import subprocess
ctrl = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py"
r = subprocess.run(["grep","-n","-E","ledger_return_not_verified_in_native_parent|no_native_result_review_after_current_stage_validation|fully_returned_review_ids|missing_native_return|consumed_native_review_chain|def .*review|def .*return",ctrl], capture_output=True, text=True)
print(r.stdout)