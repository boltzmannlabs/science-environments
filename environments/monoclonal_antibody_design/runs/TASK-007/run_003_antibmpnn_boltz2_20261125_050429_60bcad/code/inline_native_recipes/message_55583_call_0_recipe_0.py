from sci_tools import terminal
TASK="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
# Read the researcher findings digest and the benchmark reference
r = terminal(f"""
echo '=== ba metrics ==='; head -120 {TASK}/research/workers/monoclonal_benchmark_analyst_metrics.md
echo '=== reviewer audit ==='; head -80 {TASK}/research/workers/monoclonal_evidence_reviewer_v2_audit.md
""")
print(r["output"][:12000])
