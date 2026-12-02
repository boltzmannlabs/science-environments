from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
r=terminal(f"""
echo '=== FINAL LEDGER ==='; {LED} check-complete 2>&1
echo '=== FINAL CONTROLLER CLOSURE ==='; /home/boltzmann10/anaconda3/bin/python {RR}/work/check_recovery_closure.py 2>&1 | tail -1
echo '=== MONITOR ==='; /home/boltzmann10/anaconda3/bin/python -c \"import json;print(json.load(open('{RR}/monitor/latest.json'))['completion'])\"
echo '=== procs/locks ==='; ps aux | grep -cE '[b]oltz predict'; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader
""", timeout=60)
print(r["output"][:1500])
