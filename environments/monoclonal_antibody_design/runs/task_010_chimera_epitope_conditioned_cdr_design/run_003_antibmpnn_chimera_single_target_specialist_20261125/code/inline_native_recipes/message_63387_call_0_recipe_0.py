from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
echo '=== monitor latest ==='; /home/boltzmann10/anaconda3/bin/python -c \"import json;d=json.load(open('{RR}/monitor/latest.json'));print('action',d.get('action'));print('completion',d.get('completion'))\" 2>&1 | head -10
echo '=== controller configs for recovery ==='; find /home/boltzmann10/MONOCLONAL_SUBAGENT -path '*benchmark_recovery*' -name 'controller.json' -o -path '*task10*' -name 'controller.json' | grep -i recovery | head -5
echo '=== task10 controller in recovery packet dir ==='; ls -la /home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery_4_5_10_11_20261126T050919Z/task10_subagent/ | head -10
""", timeout=30)
print(r["output"][:2500])
