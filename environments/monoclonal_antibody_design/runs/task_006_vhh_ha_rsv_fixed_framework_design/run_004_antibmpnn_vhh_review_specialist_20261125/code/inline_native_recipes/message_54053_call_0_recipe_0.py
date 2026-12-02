from sci_tools import terminal
# Probe available conda envs and key evaluation tools
cmd = """
echo "=== CONDA ENVS ===";
ls /home/boltzmann10/anaconda3/envs 2>/dev/null;
echo "=== PRODIGY ===";
which prodigy-prot prodigy 2>/dev/null; /home/boltzmann10/anaconda3/envs/struct-filter/bin/python -c "import prodigy; print('prodigy', prodigy.__version__)" 2>&1 | head -3;
echo "=== AGGRESCAN3D ===";
ls /home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin 2>/dev/null | head;
echo "=== BIOPHI / ANARCI ===";
/home/boltzmann10/anaconda3/envs/rl_biophi/bin/python -c "import biophi, anarci; print('biophi ok')" 2>&1 | head -3;
echo "=== GPU/RAM LOCK DIRS ===";
ls -la /home/boltzmann10/MONOCLONAL_SUBAGENT/*.lock 2>/dev/null;
echo "=== GPU ===";
nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader 2>/dev/null;
echo "=== RAM ===";
free -g | head -2;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:6000])
