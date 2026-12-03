from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== design dir contents for one complex ==='
find {ROOT}/runs_w1_v2/diffab_design/2q8b_H_L_A -type f | head -25
echo '=== convert.py selection logic ==='
grep -n 'design_score\|sort\|pick\|select\|0000\|REF1\|score' {ROOT}/code/W1_S2_convert.py | head -30
""", timeout=30)
print(r["output"][:3500])
