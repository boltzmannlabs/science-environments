from sci_tools import terminal
r=terminal("""
echo '=== PDB 4g6j header/annotation ==='; head -5 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/structures/4g6j.pdb
echo '=== existing 4g6j diffab annotation evidence ==='
head -c 800 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w1_v2/diffab_design/4g6j_H_L_A/codesign_single_h3/*/metadata.json 2>/dev/null
echo; echo '=== reference.pdb exists in historical 4g6j run? ==='
find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w1_v2/diffab_design/4g6j_H_L_A -type f | head -10
""", timeout=30)
print(r["output"][:3000])
