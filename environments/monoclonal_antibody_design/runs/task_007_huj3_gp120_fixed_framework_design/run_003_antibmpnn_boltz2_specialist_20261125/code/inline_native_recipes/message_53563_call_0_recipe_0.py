from sci_tools import terminal
# The fixed_positions need to be integers, not strings. Let me fix that.
import json

prep_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation"

# G1: CDR1 26-33, so fixed positions are everything EXCEPT 26-33
g1_fixed = list(range(1, 26)) + list(range(34, 122))
# G2/G3: CDR3 mask at 97, 101, 103, 104, 105, 106, so fixed is everything else
g23_fixed = [p for p in range(1, 122) if p not in [97, 101, 103, 104, 105, 106]]

with open(f"{prep_dir}/g1_cdr1_fixed_positions.jsonl", "w") as f:
    f.write(json.dumps({"frozen_parent_model": {"A": g1_fixed}}) + "\n")

with open(f"{prep_dir}/g23_cdr3_fixed_positions.jsonl", "w") as f:
    f.write(json.dumps({"frozen_parent_model": {"A": g23_fixed}}) + "\n")

print("Fixed positions now integers")
print(f"G1: {g1_fixed[:5]}...{g1_fixed[-5:]}")
print(f"G23: {g23_fixed[:5]}...{g23_fixed[-5:]}")
