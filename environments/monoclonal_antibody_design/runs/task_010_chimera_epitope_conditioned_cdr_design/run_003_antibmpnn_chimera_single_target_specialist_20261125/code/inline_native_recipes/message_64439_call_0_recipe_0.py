from sci_tools import terminal
r=terminal("""
echo '=== design_pdb.py full ==='; wc -l /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/design_pdb.py; head -80 /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/design_pdb.py
echo '=== config ==='; cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/work/diffab_cfg/codesign_single_h3.yml
""", timeout=30)
print(r["output"][:5000])
