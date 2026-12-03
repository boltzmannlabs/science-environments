from sci_tools import terminal
cmd='''/home/boltzmann10/anaconda3/bin/python -c "import importlib.util; ms=['deepspeed','termcolor','ml_collections','tree','modelcif','torch_scatter']; print([(m, bool(importlib.util.find_spec(m))) for m in ms])"
'''
r=terminal(cmd,timeout=120); print(r['output'])