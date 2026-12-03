from sci_tools import terminal
cmd = """
echo "=== find prodigy binaries ===";
find /home/boltzmann10/anaconda3 -maxdepth 4 -iname '*prodigy*' 2>/dev/null | head -30;
echo "=== find prodigy python module ===";
find /home/boltzmann10/anaconda3/envs -maxdepth 6 -type d -iname 'prodigy*' 2>/dev/null | head -20;
echo "=== anaconda base bin prodigy ===";
ls -la /home/boltzmann10/anaconda3/bin/prodigy* 2>/dev/null;
head -5 /home/boltzmann10/anaconda3/bin/prodigy 2>/dev/null;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:5000])
