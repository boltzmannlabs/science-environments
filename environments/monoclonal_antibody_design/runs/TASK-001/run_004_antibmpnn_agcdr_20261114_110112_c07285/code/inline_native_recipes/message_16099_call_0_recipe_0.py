from sci_tools import write_file, read_file
# Re-read current disk file (141 lines) then rewrite via tool path that works
p = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/code/stage0_fetch_verify.py"
r = read_file(p)
print("disk lines:", r["total_lines"], "size:", r["file_size"])
