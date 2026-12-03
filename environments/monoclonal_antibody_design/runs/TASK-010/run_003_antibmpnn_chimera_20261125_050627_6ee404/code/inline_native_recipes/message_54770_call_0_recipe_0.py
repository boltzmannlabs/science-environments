from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} block --stage W2_S2_boltz2_prediction --reason 'Original local stage: auto-MSA Boltz-2 driver produced rc0/.done with zero structures; retired invalid as MSA handling defect. Corrected structure evidence recorded in runs_w2/boltz2_predictions/boltz2_validated (3-complex msa:empty pilot, real .cif + confidence). Replacement via w2s2_replacement.json (v2) not materialized: W2_S3 evaluation already completed from AntiBMPNN fixed-backbone designs, and the Boltz-2 arm is a bounded non-required independent-structure pilot, not on the required-endpoint path.' 2>&1
echo '=== ready now ==='; {LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print([x['id'] for x in d])"
""", timeout=30)
print(r["output"][:3000])
