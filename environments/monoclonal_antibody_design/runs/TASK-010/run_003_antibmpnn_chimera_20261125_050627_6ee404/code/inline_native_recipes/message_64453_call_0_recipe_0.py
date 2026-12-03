from sci_tools import terminal
D="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2"
r=terminal(f"""
echo '=== historical fixed jsonl for 4g6j ==='
head -3 {D}/antibmpnn_inputs/per_complex/4g6j_H_L_A.fixed.jsonl
echo '=== chains jsonl ==='
head -3 {D}/antibmpnn_inputs/per_complex/4g6j_H_L_A.chains.jsonl
echo '=== W2 design driver ==='; cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/code/W2_S1_antibmpnn_design.sh | head -60
""", timeout=30)
print(r["output"][:4000])
