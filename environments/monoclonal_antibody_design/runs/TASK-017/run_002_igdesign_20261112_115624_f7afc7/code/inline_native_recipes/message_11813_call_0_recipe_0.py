from sci_tools import terminal
# Check if the process is running and any output
out = terminal("""ps aux | grep run_igdesign_mmap | grep -v grep | head -3
echo '---'
ls -la /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/hcdr3_only_results.csv 2>/dev/null || echo 'no output csv yet'
echo '--- GPU ---'
nvidia-smi --query-gpu=memory.used --format=csv,noheader""")
print(out["output"][:1500])
