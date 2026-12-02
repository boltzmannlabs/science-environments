from sci_tools import terminal
out = terminal("""echo '=== disk ==='; df -h /home/boltzmann10 | tail -1
echo '=== RAM ==='; free -g | head -2
echo '=== conda envs dir space ==='; du -sh /home/boltzmann10/anaconda3/envs 2>/dev/null
echo '=== nproc ==='; nproc""")
print(out["output"][:1500])
