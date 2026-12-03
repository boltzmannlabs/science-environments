from sci_tools import terminal
out = terminal("""ps aux | grep run_igdesign_mmap | grep -v grep | awk '{print "PID",$2,"MEM",$4"%","TIME",$10}' | head -2
echo '--- GPU ---'; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
echo '--- output ---'; ls -la /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/hcdr3_only_results.csv 2>/dev/null || echo 'no output yet'""")
print(out["output"][:800])
