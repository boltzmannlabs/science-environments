from sci_tools import terminal
import os
TASK="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
RUN=f"{TASK}/run_001_huj3_cdr_fixed_framework_design"

# Count sequences in each generation output and check resource state
r = terminal(f"""
echo '=== G1 seq count ==='; grep -c '^>' '{RUN}/02_generation/g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa'
echo '=== G3 seq count ==='; grep -c '^>' '{RUN}/02_generation/g3_cdr3_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa'
echo '=== G2 seq count ==='; grep -c '^>' '{RUN}/02_generation/g2_cdr3_pmpnn/seqs/frozen_parent_model.fa'
echo '=== G2 header sample ==='; head -4 '{RUN}/02_generation/g2_cdr3_pmpnn/seqs/frozen_parent_model.fa'
echo '=== G3 header sample ==='; head -4 '{RUN}/02_generation/g3_cdr3_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa'
echo '=== RESOURCES ==='; free -m | head -2; nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader
echo '=== LOCK ==='; ls -la /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>/dev/null
""")
print(r["output"])
