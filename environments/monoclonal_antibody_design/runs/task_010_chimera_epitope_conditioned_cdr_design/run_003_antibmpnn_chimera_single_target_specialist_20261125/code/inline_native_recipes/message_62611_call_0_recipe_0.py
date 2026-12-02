from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== AntiBMPNN seq output shape ==='
(head -8 {ROOT}/runs_w2/antibmpnn_design/2q8b_H_L_A/seqs/*.fa 2>/dev/null | head -20) || true
ls {ROOT}/runs_w2/antibmpnn_design/2q8b_H_L_A/seqs/ | head -10
echo '=== how W2 picks candidate ==='
grep -n 'T=\|score\|pick\|sorted\|first' {ROOT}/code/W2_S3_convert_evaluate.py | head -30
""", timeout=30)
print(r["output"][:3000])
