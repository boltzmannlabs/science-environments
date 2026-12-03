from sci_tools import terminal
cmd = """
echo "=== editable pth ===";
cat /home/boltzmann10/anaconda3/envs/rl_biophi/lib/python3.10/site-packages/__editable__.biophi-1.0.11.pth;
echo "=== finder ===";
head -30 /home/boltzmann10/anaconda3/envs/rl_biophi/lib/python3.10/site-packages/__editable___biophi_1_0_11_finder.py;
echo "=== target exists? ===";
ls -d /home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi 2>/dev/null;
echo "=== try PYTHONPATH to that source ===";
env PYTHONPATH=/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi /home/boltzmann10/anaconda3/envs/rl_biophi/bin/python -c "import biophi; from biophi.humanization.methods.humanness import OASisParams; print('OK', biophi.__file__)" 2>&1 | head -8;
echo "=== abnumber available? ===";
env PYTHONPATH=/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi /home/boltzmann10/anaconda3/envs/rl_biophi/bin/python -c "import abnumber; print('abnumber',abnumber.__version__)" 2>&1 | head -5;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:5000])
