from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
for sub in ["validate","schedule","invalidate","record-job","record-review","replace-stage","ready","check-complete","reconcile","block","decide"]:
    r = terminal(f"{LED} {sub} --help 2>&1 | head -25", timeout=20)
    print("="*15, sub)
    print(r["output"][:1200])
