from sci_tools import terminal, read_file
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== reconciliation log ==='; cat {OUT}/reconciliation.log
echo '=== validated markers ==='; ls -1 {OUT}/boltz2_validated/*.valid 2>/dev/null
echo '=== cif/conf counts ==='; find {OUT}/boltz2_validated -name '*.cif' | wc -l; find {OUT}/boltz2_validated -name 'confidence_*.json' | wc -l
echo '=== ps ==='; ps aux | grep -E 'W2_S2_boltz2_predict_validated|boltz predict' | grep -v grep | head -3
""", timeout=30)
print(r["output"][:3000])
