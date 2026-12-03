from sci_tools import terminal
import json, hashlib, os
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
echo '=== research_records ==='; ls -la {RR}/research_records/ 2>&1
echo '=== hashes ==='
for f in {RR}/research_records/*.json; do echo -n "$(basename $f): "; sha256sum "$f" | cut -d' ' -f1; done
echo '=== recovery assignment hash ==='; sha256sum {RR}/RECOVERY_ASSIGNMENT.json | cut -d' ' -f1
echo '=== RAM/GPU ==='; free -m | sed -n '2p'; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader
""", timeout=30)
print(r["output"][:3000])
