from sci_tools import terminal
# 1) Look for existing checkpoints
out = terminal("""find /home/boltzmann10 -maxdepth 5 -iname '*igdesign*.ckpt' -o -maxdepth 5 -iname '*igmpnn*.ckpt' 2>/dev/null | head; echo '---envs---'; ls /home/boltzmann10/anaconda3/envs/ 2>/dev/null""")
print(out["output"])
