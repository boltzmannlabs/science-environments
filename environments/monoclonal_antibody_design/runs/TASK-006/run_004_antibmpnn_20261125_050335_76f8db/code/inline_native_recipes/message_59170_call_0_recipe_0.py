from sci_tools import patch
p="/home/boltzmann10/.sci/cache/scratch/closure_probe_t6.py"
d=open(p).read()
d=d.replace('controller.routing(db,str(home),target,None)','controller.routing(db,home,target,None)')
d=d.replace('controller.routing(db,str(home),t2,None)','controller.routing(db,home,t2,None)')
open(p,"w").write(d)
