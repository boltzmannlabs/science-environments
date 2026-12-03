from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
sleep 100
echo '=== log ==='; tail -6 {OUT}/reconciliation.log
echo '=== valid markers ==='; ls -1 {OUT}/boltz2_validated/*.valid 2>/dev/null
echo '=== cif/conf ==='; find {OUT}/boltz2_validated -name '*.cif' | wc -l; find {OUT}/boltz2_validated -name 'confidence_*.json' | wc -l
echo '=== ps count ==='; ps aux | grep -c '[b]oltz predict'
""", timeout=200)
print(r["output"][:2000])
