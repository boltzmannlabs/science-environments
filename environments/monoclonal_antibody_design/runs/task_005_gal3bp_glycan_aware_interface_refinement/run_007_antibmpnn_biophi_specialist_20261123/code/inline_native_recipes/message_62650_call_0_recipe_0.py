import json, subprocess
from pathlib import Path
rp="/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery_4_5_10_11_20261126T050919Z/task5_subagent/resume_prompt.txt"
print("=== resume prompt ==="); print(Path(rp).read_text()[:3000])
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
print("\n=== recovery root tree ===")
for p in sorted(REC.rglob("*")):
    if p.is_file(): print(" ",p.relative_to(REC),p.stat().st_size)
    elif p.is_dir(): print("  DIR",p.relative_to(REC))
elif_=None