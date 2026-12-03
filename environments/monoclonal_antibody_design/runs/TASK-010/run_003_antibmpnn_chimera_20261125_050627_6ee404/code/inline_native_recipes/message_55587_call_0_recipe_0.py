from sci_tools import terminal
OUT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== .done still present ==='; ls -1 {OUT}/*.done 2>/dev/null | wc -l
echo '=== .invalid_done present ==='; ls -1 {OUT}/*.invalid_done 2>/dev/null | wc -l
echo '=== reconciliation.log ==='; cat {OUT}/reconciliation.log
echo '=== validated arm ==='; ls -1 {OUT}/boltz2_validated/*.valid 2>/dev/null | wc -l
find {OUT}/boltz2_validated -name '*.cif' | wc -l
find {OUT}/boltz2_validated -name 'confidence_*.json' | wc -l
echo '=== stray doubled-path dir? ==='; find {OUT} -maxdepth 2 -type d -name home 2>/dev/null
""", timeout=30)
print(r["output"][:3000])
