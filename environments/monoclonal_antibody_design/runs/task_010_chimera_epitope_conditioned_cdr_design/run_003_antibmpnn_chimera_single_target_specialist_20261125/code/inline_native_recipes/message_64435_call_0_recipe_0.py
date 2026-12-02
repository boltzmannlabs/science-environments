from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
E="/home/boltzmann10/NAGAJYOTHI/audited_benchmarks_20261109/chimera-bench"
r=terminal(f"""
echo '=== official evaluator used in original run ==='
find {ROOT}/work/benchmark_shim -type f | head -20
echo '=== W1_S3 evaluator script ==='
head -80 {ROOT}/code/W1_S3_evaluate.py
""", timeout=30)
print(r["output"][:5000])
