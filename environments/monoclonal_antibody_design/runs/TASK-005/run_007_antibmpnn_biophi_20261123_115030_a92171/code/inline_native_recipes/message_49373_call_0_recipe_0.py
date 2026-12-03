import subprocess
# The reviewer allows: compute it with a qualified caller OR relabel not-delivered. Check ANARCI (not anarcii) - it can output germline? Check the older ANARCI tool and the Antibody_Numbering platform job (has germline? Contract said property AbNumber = numbering only). Check platform Antibody_Prediction? No.
# Check igblast binary presence and the ANARCI package in base python (imports?)
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH /home/boltzmann10/anaconda3/bin/python -c 'import anarci; print(\"anarci OK\", anarci.__version__ if hasattr(anarci,\"__version__\") else \"\")' 2>&1 | tail -1"], capture_output=True, text=True)
print("anarci:", r.stdout.strip())
r = subprocess.run(["/bin/bash","-c","which igblastn igblastp 2>/dev/null; ls /home/boltzmann10/anaconda3/share 2>/dev/null | grep -i igblast; find /home/boltzmann10/anaconda3 -maxdepth 3 -iname '*igblast*' 2>/dev/null | head -3"], capture_output=True, text=True)
print("igblast:", r.stdout.strip() or "none")
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH /home/boltzmann10/anaconda3/bin/python -c 'import anarcii; print([m for m in dir(anarcii) if not m.startswith(\"_\")][:20])' 2>&1 | tail -1"], capture_output=True, text=True)
print("anarcii mods:", r.stdout.strip())