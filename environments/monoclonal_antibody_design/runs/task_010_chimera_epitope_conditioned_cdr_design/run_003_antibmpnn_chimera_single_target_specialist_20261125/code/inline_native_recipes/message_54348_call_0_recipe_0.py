from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== reconciliation log ==='; cat {OUT}/reconciliation.log 2>/dev/null
echo '=== validated markers ==='; ls -1 {OUT}/boltz2_validated/*.valid 2>/dev/null
echo '=== ps ==='; ps aux | grep -E 'W2_S2_boltz2_predict_validated|boltz predict' | grep -v grep | head -5
""", timeout=30)
print(r["output"][:3000])
