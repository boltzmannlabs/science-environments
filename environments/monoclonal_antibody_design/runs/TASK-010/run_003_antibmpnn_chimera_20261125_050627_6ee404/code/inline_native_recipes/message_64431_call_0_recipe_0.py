from sci_tools import terminal
r=terminal("""
echo '=== diffab design_pdb.py argparse ==='
/home/boltzmann10/anaconda3/envs/diffab/bin/python /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/design_pdb.py --help 2>&1 | head -40
echo '=== hist W1 driver ==='; cat /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/code/W1_S1_diffab_design.sh | head -50
""", timeout=90)
print(r["output"][:4500])
