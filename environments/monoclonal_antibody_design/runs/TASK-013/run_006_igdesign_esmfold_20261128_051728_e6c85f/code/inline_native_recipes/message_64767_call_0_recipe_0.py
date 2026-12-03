from sci_tools import terminal
BASE="/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction"
print(terminal(f"""
echo '=== wrapper tail ==='
sed -n '120,220p' /home/boltzmann10/MONOCLONAL_SUBAGENT/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_20261121T065535Z/code/run_igdesign_mmap_task17.py
echo '=== full_config.json ==='; cat {BASE}/inputs/execution_records/full_config.json
echo; echo '=== tool_details.json ==='; cat {BASE}/inputs/execution_records/tool_details.json
echo; echo '=== task17 igdesign config yaml ==='
find /home/boltzmann10/MONOCLONAL_SUBAGENT/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_20261121T065535Z -name '*.yaml' -o -name '*.yml' 2>/dev/null | sed -n '1,30p'
""")["output"])
