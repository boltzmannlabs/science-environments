from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== config sampling params ==='; cat {ROOT}/work/diffab_cfg/codesign_single_h3.yml | head -50
echo '=== RAW SEQUENCES file? ==='; find {ROOT}/runs_w1_v2 -iname '*seq*' -o -iname '*fasta*' -o -iname '*score*' | head -20
""", timeout=30)
print(r["output"][:2500])
