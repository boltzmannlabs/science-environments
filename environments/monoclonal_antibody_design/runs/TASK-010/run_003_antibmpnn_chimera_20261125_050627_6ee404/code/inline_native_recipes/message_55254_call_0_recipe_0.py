from sci_tools import terminal
r = terminal("""
echo '=== base python torch ==='
/home/boltzmann10/anaconda3/bin/python -c "import torch,numpy;print('base torch',torch.__version__)" 2>&1 | head -3
echo '=== struct-filter python torch ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python -c "import torch,numpy;print('sf torch',torch.__version__)" 2>&1 | head -3
""", timeout=60)
print(r["output"][:1500])
