from sci_tools import terminal
r=terminal("sed -n '1295,1345p;1430,1525p;1535,1580p;2150,2235p' /home/boltzmann10/.sci/cache/scratch/tfold_task003/tfold_paper.txt",timeout=120); print(r['output'])