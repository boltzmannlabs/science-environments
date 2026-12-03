from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== W2_S3 convert X handling ==='; grep -n "'X'\|X\b\|replace\|mask\|native_seq\|designed" {ROOT}/code/W2_S3_convert_evaluate.py | head -30
echo '=== historical 4g6j W2 designed_h3 from per-complex csv ==='; grep '^4g6j' {ROOT}/runs_w2/eval_v2/evaluation_per_complex.csv
""", timeout=30)
print(r["output"][:3000])
