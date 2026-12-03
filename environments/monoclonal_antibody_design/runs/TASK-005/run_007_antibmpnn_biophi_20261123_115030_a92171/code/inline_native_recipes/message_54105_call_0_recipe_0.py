from sci_tools import read_file
ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# import_return (324-360), record_review (547-635), reconcile area
for off,lim in [(300,70),(540,100),(600,80)]:
    print(f"\n===== lines {off}-{off+lim} =====")
    print(read_file(ledger, offset=off, limit=lim)["content"])