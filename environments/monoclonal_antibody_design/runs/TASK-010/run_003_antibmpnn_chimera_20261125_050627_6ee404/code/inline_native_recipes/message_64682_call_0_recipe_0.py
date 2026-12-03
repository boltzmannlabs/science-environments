from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
echo '=== monitor latest ==='; /home/boltzmann10/anaconda3/bin/python -c \"import json;d=json.load(open('{NR}/monitor/latest.json'));print('action',d.get('action'));print('completion',d.get('completion'))\" 2>&1 | head -15
echo '=== controller config ==='; find /home/boltzmann10/MONOCLONAL_SUBAGENT/task10_single_target_launch_20261126T072534Z -name 'controller*.json' | head
""", timeout=30)
print(r["output"][:2500])
