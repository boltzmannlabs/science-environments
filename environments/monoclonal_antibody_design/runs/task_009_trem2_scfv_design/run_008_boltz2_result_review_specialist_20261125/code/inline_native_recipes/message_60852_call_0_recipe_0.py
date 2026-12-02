from sci_tools import search_files
r=search_files(pattern="every endpoint needs definition|def import_plan|endpoint.*control_id",path="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py",output_mode="content",context=3)
print(r.get("content",""))
