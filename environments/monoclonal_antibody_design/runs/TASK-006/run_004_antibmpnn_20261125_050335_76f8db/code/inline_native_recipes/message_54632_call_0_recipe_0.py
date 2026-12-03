from sci_tools import terminal
cmd = """
echo "=== A3D.csv head ==="; head -8 /home/boltzmann10/.sci/cache/scratch/a3d_test/A3D.csv;
echo "=== config.ini ==="; head -40 /home/boltzmann10/.sci/cache/scratch/a3d_test/config.ini;
"""
out = terminal(cmd, timeout=60)
print(out["output"][:4000])
