from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
echo '=== ST3 log ==='; cat {NR}/.execution/attempts/ce1db1233eaf48cf90306e565d516898/output.log
echo '=== control ==='; cat {NR}/runs/evaluation/control.json 2>/dev/null
echo '=== per-candidate head ==='; head -4 {NR}/runs/evaluation/per_candidate.csv 2>/dev/null
""", timeout=30)
print(r["output"][:3500])
