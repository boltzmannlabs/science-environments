import subprocess, os
# Check igdesign env import viability with proper isolation
env={k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
py="/home/boltzmann10/anaconda3/envs/igdesign/bin/python"
script='''
import sys, os
print("py", sys.version.split()[0])
try:
 import torch; print("torch", torch.__version__, "cuda", torch.cuda.is_available())
except Exception as e: print("torch ERR", repr(e))
try:
 import igdesign; print("igdesign OK", igdesign.__file__)
except Exception as e: print("igdesign ERR", repr(e))
'''
open("/tmp/chk_ig.py","w").write(script)
r=subprocess.run([py,"/tmp/chk_ig.py"],capture_output=True,text=True,env=env,timeout=120)
print("IGDESIGN ENV:\n",r.stdout,r.stderr[:800])
