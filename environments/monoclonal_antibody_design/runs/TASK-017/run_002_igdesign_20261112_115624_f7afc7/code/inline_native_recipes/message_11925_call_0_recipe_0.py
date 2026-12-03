from sci_tools import terminal
out = terminal("""ps aux | grep run_igdesign_mmap | grep -v grep | awk '{print $2, $4"%mem", $11, $12}' | head -2
echo '--- GPU ---'; nvidia-smi --query-gpu=memory.used --format=csv,noheader
echo '--- output csv ---'; ls -la /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/hcdr3_only_results.csv 2>/dev/null || echo 'not yet'""")
print(out["output"][:1200])
