from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== log ==='; cat {OUT}/reconciliation.log
echo '=== valid markers ==='; ls -1 {OUT}/boltz2_validated/*.valid 2>/dev/null | wc -l
echo '=== cif/conf ==='; find {OUT}/boltz2_validated -name '*.cif' | wc -l; find {OUT}/boltz2_validated -name 'confidence_*.json' | wc -l
echo '=== ps count ==='; ps aux | grep -c '[b]oltz predict'
echo '=== gpu ==='; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
""", timeout=30)
print(r["output"][:2000])
