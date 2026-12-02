from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== DiffAb metadata.json ==='
head -c 2000 {ROOT}/runs_w1_v2/diffab_design/2q8b_H_L_A/codesign_single_h3/2q8b.pdb_2026_11_24__16_13_32/metadata.json
echo; echo '=== log tail ==='
tail -20 {ROOT}/runs_w1_v2/diffab_design/2q8b_H_L_A/codesign_single_h3/2q8b.pdb_2026_11_24__16_13_32/log.txt
""", timeout=30)
print(r["output"][:4000])
