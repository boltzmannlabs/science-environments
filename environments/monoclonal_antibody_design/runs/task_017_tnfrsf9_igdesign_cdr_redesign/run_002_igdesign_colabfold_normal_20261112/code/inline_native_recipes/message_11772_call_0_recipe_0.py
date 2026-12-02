from sci_tools import terminal
out = terminal("""echo '=== checkpoints ==='; ls -la /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/ 2>/dev/null | awk '{print $5, $9}'
echo '=== conda env igdesign ==='; ls /home/boltzmann10/anaconda3/envs/igdesign/bin/python 2>/dev/null && echo 'python exists' || echo 'still installing'
echo '=== download log tail ==='; tail -3 /home/boltzmann10/.sci/cache/scratch/tnfrsf9/dl_lm.log 2>/dev/null
tail -3 /home/boltzmann10/.sci/cache/scratch/tnfrsf9/dl_pmpnn.log 2>/dev/null""")
print(out["output"][:2000])
