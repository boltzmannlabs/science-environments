from sci_tools import terminal
# Now I understand the issue. When using --pdb_path, the script:
# 1. Creates chain_id_dict itself from pdb_path_chains
# 2. But if chain_id_jsonl is provided, it overwrites with the jsonl content
# 3. The jsonl needs to be keyed by the PDB name (without .pdb extension)
#
# The PDB name from parse_PDB is 'frozen_parent_model' (without .pdb)
# So the jsonl should be: {"frozen_parent_model": {"A": "design"}}
#
# For fixed_positions_jsonl, it should be: {"frozen_parent_model": {"A": [1, 2, ...]}}
#
# Let me fix the jsonl files

# G1: CDR1 26-33, so fixed positions are everything EXCEPT 26-33
# Fixed: 1-25, 34-121
g1_fixed = list(range(1, 26)) + list(range(34, 122))
# G2/G3: CDR3 mask at 97, 101, 103, 104, 105, 106, so fixed is everything else
g23_fixed = [p for p in range(1, 122) if p not in [97, 101, 103, 104, 105, 106]]

import json
prep_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation"

# Write fixed jsonl files
with open(f"{prep_dir}/g1_cdr1_chain_id.jsonl", "w") as f:
    f.write(json.dumps({"frozen_parent_model": {"A": "design"}}) + "\n")

with open(f"{prep_dir}/g1_cdr1_fixed_positions.jsonl", "w") as f:
    f.write(json.dumps({"frozen_parent_model": {"A": [str(p) for p in g1_fixed]}}) + "\n")

with open(f"{prep_dir}/g23_cdr3_chain_id.jsonl", "w") as f:
    f.write(json.dumps({"frozen_parent_model": {"A": "design"}}) + "\n")

with open(f"{prep_dir}/g23_cdr3_fixed_positions.jsonl", "w") as f:
    f.write(json.dumps({"frozen_parent_model": {"A": [str(p) for p in g23_fixed]}}) + "\n")

print("Fixed jsonl files written")
print(f"G1 fixed positions: {len(g1_fixed)} (should be 113 = 121-8)")
print(f"G23 fixed positions: {len(g23_fixed)} (should be 115 = 121-6)")
