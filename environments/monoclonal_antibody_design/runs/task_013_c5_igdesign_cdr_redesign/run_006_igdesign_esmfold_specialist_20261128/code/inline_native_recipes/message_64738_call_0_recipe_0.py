from sci_tools import terminal
BASE="/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction"
print(terminal(f"""
echo '=== masks.json ==='; cat {BASE}/inputs/masks.json
echo; echo '=== ag_crop.json ==='; cat {BASE}/inputs/ag_crop.json
echo; echo '=== saved_artifacts.csv ==='; cat {BASE}/inputs/saved_artifacts.csv
echo; echo '=== workflow.md ==='; cat {BASE}/workflow.md
echo; echo '=== run.yaml ==='; cat {BASE}/run.yaml
echo; echo '=== Eculizumab-C5.csv head ==='; sed -n '1,3p' {BASE}/inputs/Eculizumab-C5.csv | cut -c1-400
""")["output"])
