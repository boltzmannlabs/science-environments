p="/home/boltzmann10/.sci/cache/scratch/repair_controller_t6.py"
d=open(p).read()
d=d.replace('cfgp.write_text(json.dumps(cfg,indent=2)+"\\n")', 'cfgp.write_text(json.dumps(cfg,indent=2))')
open(p,"w").write(d)
from sci_tools import terminal
out=terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/repair_controller_t6.py",timeout=60)
print(out["output"][:1500])
