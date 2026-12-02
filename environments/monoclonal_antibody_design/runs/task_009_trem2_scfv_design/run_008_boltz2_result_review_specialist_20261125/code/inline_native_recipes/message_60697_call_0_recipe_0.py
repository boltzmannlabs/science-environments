from sci_tools import search_files
r=search_files(pattern="def (import_return|check_complete|cmd_import_return|worker_coverage|record_review)", path="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", output_mode="content", context=2)
print(r.get("content","")[:2000])
