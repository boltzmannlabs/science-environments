from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
echo '=== try replace blocked W2_S2 with v2 replacement ==='
{LED} replace-stage --stage W2_S2_boltz2_prediction --file {ROOT}/.execution/w2s2_replacement.json --reason 'Corrected MSA handling: auto-MSA driver wrote rc0/.done with zero structures; replacement builds manifest from 3 real msa:empty predictions with .cif + confidence, preserving workflow/operation/endpoints/dependencies.' 2>&1
echo '=== ready ==='; {LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;print([x['id'] for x in json.load(sys.stdin)])"
""", timeout=30)
print(r["output"][:2000])
