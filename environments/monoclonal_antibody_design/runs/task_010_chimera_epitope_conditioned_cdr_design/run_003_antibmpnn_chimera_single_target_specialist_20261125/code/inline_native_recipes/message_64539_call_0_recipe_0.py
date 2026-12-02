from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
r=terminal(f"""
{LED} invalidate --stage ST4_bundle --reason 'Observed interface defect: sha() called on sequence string; partial outputs written to canonical paths; preserve and replace via supported archive path.' 2>&1
echo '=== state ==='; /home/boltzmann10/anaconda3/bin/python -c \"import sqlite3;db=sqlite3.connect('{NR}/.execution/ledger.sqlite3');print(db.execute(\\\"select state,superseded_by from stages where id='ST4_bundle'\\\").fetchone())\"
""", timeout=30)
print(r["output"][:1000])
