import subprocess, os
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","/tmp/val_t9.py"],capture_output=True,text=True,
                 env={k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")})
print("rc",r.returncode)
print(r.stdout, r.stderr)
