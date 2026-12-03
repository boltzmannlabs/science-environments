import subprocess
code = r'''
import freesasa
s = freesasa.Structure("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/raw/arms/CTRL-REF_complex.pdb")
# API probe
print("calc signature:", freesasa.calc.__doc__)
r = freesasa.calc(s)
print("default calc OK:", r.totalArea())
# with parameters
try:
    from freesasa import Parameters
    p = Parameters()
    p.setProbeRadius(1.4)
    r2 = freesasa.calc(s, p)
    print("Parameters-object calc OK:", r2.totalArea())
except Exception as e:
    print("Parameters route:", e)
'''
open("/home/boltzmann10/.sci/cache/scratch/dbg_freesasa.py","w").write(code)
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/dbg_freesasa.py"], capture_output=True, text=True)
print(r.stdout[-600:], r.stderr[-300:])