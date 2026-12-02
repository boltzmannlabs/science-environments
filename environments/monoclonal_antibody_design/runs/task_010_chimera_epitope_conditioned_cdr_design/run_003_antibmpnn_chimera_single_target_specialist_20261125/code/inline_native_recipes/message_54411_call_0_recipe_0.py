from sci_tools import terminal
OUT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== 2r0l log tail ==='; tail -12 {OUT}/boltz2_validated/2r0l_H_L_A.log 2>/dev/null
echo '=== GPU now ==='; nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
echo '=== cif in 2r0l ==='; find {OUT}/boltz2_validated/2r0l_H_L_A -name '*.cif' 2>/dev/null | wc -l
""", timeout=30)
print(r["output"][:3000])
