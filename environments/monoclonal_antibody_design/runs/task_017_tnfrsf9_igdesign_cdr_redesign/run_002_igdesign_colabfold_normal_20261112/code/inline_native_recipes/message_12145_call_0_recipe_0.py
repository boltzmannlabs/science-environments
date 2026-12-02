from sci_tools import read_file, terminal
# Read both configs
for c in ["hcdr3_only", "hcdr123"]:
    r = read_file(f"/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/configs/{c}.yaml")
    print(f"===== {c}.yaml =====")
    print(r["content"][:1800])
# Check HCDR3 run progress
out = terminal("ps aux | grep run_igdesign_mmap | grep -v grep | awk '{print $2, $4\"%mem\"}' | head -2; echo '--- GPU ---'; nvidia-smi --query-gpu=memory.used --format=csv,noheader")
print("===== HCDR3 run =====")
print(out["output"][:600])
