import subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
probe = '''
import time, sys
t0=time.time()
import numpy as np; print("numpy %.1fs" % (time.time()-t0), flush=True)
from scipy.spatial import cKDTree; print("scipy %.1fs" % (time.time()-t0), flush=True)
from pdbfixer import PDBFixer; print("pdbfixer %.1fs" % (time.time()-t0), flush=True)
t1=time.time()
from openmm import app, unit, Platform
print("openmm import %.1fs" % (time.time()-t1), flush=True)
t1=time.time()
p = Platform.getPlatformByName("OpenCL")
print("OpenCL platform get %.1fs" % (time.time()-t1), flush=True)
import json, os
ROOT = "''' + str(ROOT) + '''"
t1=time.time()
atoms=[]
for l in open(ROOT+"/raw/arms/CTRL-REF_complex.pdb"):
    if l.startswith(("ATOM","HETATM")) and l[76:78].strip() != "H":
        atoms.append(1)
print("pdb parse %.1fs n=%d" % (time.time()-t1, len(atoms)), flush=True)
t1=time.time()
import openmm
integ = openmm.LangevinMiddleIntegrator(300*unit.kelvin, 1/unit.picosecond, 2.0*unit.femtoseconds)
print("integrator %.1fs" % (time.time()-t1), flush=True)
'''
Path("/home/boltzmann10/.sci/cache/scratch/probe_md_prelude.py").write_text(probe)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && timeout 180 env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python -u /home/boltzmann10/.sci/cache/scratch/probe_md_prelude.py"], capture_output=True, text=True)
print("EXIT", r.returncode); print(r.stdout[-800:]); print("ERR", r.stderr[-400:])