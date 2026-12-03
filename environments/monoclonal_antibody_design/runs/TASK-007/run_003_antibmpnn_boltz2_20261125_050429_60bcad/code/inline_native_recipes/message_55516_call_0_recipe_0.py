from sci_tools import terminal
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
for cmd in ["init", "import-plan", "import-return", "validate", "decide", "schedule", "record-review", "check-complete"]:
    r = terminal(f"python3 {LEDGER} --root /tmp/x {cmd} --help 2>&1")
    print(f"=== {cmd} ===")
    print(r["output"][:2500])
    print()
