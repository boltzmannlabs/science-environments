from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
F="{NR}/runs/generation/raw/seed42/seqs/4g6j|antibmpnn_020|N-0.0|T-0.1.fa"
head -8 "$F"
""", timeout=30)
print(r["output"][:3000])
