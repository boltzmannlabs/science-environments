from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/code/s03_build_arms.py")
t = p.read_text()
# remove the broken finally block
t = t.replace('''print("build manifest written")
finally:
    fcntl.flock(lock_fd, fcntl.LOCK_UN); lock_fd.close()''', '''print("build manifest written")
fcntl.flock(lock_fd, fcntl.LOCK_UN); lock_fd.close()''')
import ast; ast.parse(t); print("syntax OK")
p.write_text(t)
# Check order: lock acquisition happens before platform; manifest end releases. Good.
# Now a bounded pilot with OpenCL (GPU idle). Run in background to avoid kernel timeout, poll.
import subprocess, os
pilot = t.replace('''ARMS = {"CTRL-REF": (controls["CTRL-REF"]["VH"], controls["CTRL-REF"]["VL"]),
        "CTRL-MUT1": (controls["CTRL-MUT1"]["VH"], controls["CTRL-MUT1"]["VL"])}''',
'''ARMS = {"PILOT-REF": (controls["CTRL-REF"]["VH"], controls["CTRL-REF"]["VL"])}''')
pilot = pilot.replace('OUT = os.path.join(ROOT, "raw", "arms")', 'OUT = "/home/boltzmann10/.sci/cache/scratch/pilot_arms"')
pilot = pilot.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', 'ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"')
Path("/home/boltzmann10/.sci/cache/scratch/pilot_s03.py").write_text(pilot)
log = open("/home/boltzmann10/.sci/cache/scratch/pilot_s03.log", "w")
proc = subprocess.Popen(["/bin/bash","-c","cd /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/pilot_s03.py"], stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
print("pilot pid", proc.pid)