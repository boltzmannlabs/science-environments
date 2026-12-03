from sci_tools import terminal
BASE="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
print(terminal(f"""
echo '=== boltz2 submitted requests (native/ref) ==='
find {BASE}/src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/submitted_requests/boltz2 -maxdepth 3 -type f | sed -n '1,60p'
echo '=== esmfold structures ==='
find {BASE}/results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/structures/esmfold -maxdepth 2 -type f | sed -n '1,30p'
echo '=== selected evaluated candidates csv ==='
head -20 {BASE}/results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/selected_evaluated_candidates.csv
""")["output"])
