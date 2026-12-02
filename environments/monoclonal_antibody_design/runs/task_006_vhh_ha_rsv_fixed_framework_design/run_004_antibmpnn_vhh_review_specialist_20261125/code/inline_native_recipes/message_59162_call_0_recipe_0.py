from sci_tools import terminal
out=terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/closure_probe_t6.py",timeout=120)
print(out["output"][:8000])
print("ERR?",out.get("exit_code"))
