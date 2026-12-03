from pathlib import Path
import json
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
# Full endpoint table from benchmark protocol
txt=(TASK/'research/benchmark_protocol.md').read_text()
lines=txt.splitlines()
print("=== endpoint table area L26-L55 ===")
for i in range(25,60):
    if i<len(lines): print(f"L{i+1}: {lines[i]}")
