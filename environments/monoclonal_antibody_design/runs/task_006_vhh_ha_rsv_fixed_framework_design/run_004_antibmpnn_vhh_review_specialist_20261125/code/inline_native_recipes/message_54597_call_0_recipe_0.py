from sci_tools import terminal
cmd = """
echo "=== aggrescan help full ===";
/home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan -h 2>&1 | tail -30;
echo "=== find config.ini ===";
find /home/boltzmann10/anaconda3/envs/aggrescan3d_py27 -iname '*.ini' 2>/dev/null | grep -i config | head -20;
echo "=== aggrescan python package docs ===";
find /home/boltzmann10/anaconda3/envs/aggrescan3d_py27 -iname '*readme*' -o -iname '*configReadme*' 2>/dev/null | grep -i aggre | head -10;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:5000])
