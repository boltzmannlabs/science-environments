from sci_tools import terminal
# I see - the CSV format is: PDB_ID,fixed_positions (space-separated)
# And chain_list specifies which chains to design.
# Let me create the CSV and run G2 properly.

# Create the position CSV
g23_fixed = [p for p in range(1, 122) if p not in [97, 101, 103, 104, 105, 106]]
position_csv = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g2_cdr3_pmpnn/fixed_positions.csv"
with open(position_csv, "w") as f:
    f.write("PDB_ID,fixed_positions\n")
    f.write(f"frozen_parent_model,{' '.join(str(p) for p in g23_fixed)}\n")

print(f"CSV created with {len(g23_fixed)} fixed positions")
