import subprocess
env = {k: v for k, v in __import__("os").environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH /home/boltzmann10/anaconda3/bin/python -c 'from Prodigy import __version__' 2>&1; env -u PYTHONPATH /home/boltzmann10/anaconda3/bin/python -c 'import Prodigy; print(getattr(Prodigy,\"__version__\",\"no-attr\"))' 2>&1; head -3 /home/boltzmann10/anaconda3/lib/python3.12/site-packages/Prodigy-*.dist-info/METADATA 2>/dev/null"], capture_output=True, text=True, env=env)
print(r.stdout, r.stderr[:200])