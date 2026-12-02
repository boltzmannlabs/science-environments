from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
RR=f"{ROOT}/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
echo '=== recovery root exists? ==='; ls -la {RR} 2>&1 | head -15
echo '=== original bundle ==='; ls -1 {ROOT}/chimera_cdr_results/
echo '=== bundle scoring source ==='; grep -n 'score\|aar\|fnat\|sort\|rank' {ROOT}/work/build_results_bundle.py | head -25
echo '=== gpu/ram locks ==='; ls -la /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock 2>/dev/null
echo '=== gpu ==='; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader
""", timeout=30)
print(r["output"][:3500])
