from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
grep -n 'clash\|steric\|pairing\|disulfide\|CYS' {NR}/code/ST3_evaluate.py | head -20
echo '=== eligibility ==='; cat {NR}/runs/evaluation/eligibility.json
""", timeout=30)
print(r["output"][:1500])
