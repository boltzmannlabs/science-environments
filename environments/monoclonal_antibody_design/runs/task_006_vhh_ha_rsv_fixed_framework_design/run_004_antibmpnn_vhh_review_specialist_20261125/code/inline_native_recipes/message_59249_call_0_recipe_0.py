p="/home/boltzmann10/.sci/cache/scratch/repair_controller_t6.py"
d=open(p).read()
d=d.replace('json.dumps(cfg,indent=2)+"\\n")', 'json.dumps(cfg,indent=2))')
open(p,"w").write(d)
print(d[-200:])
