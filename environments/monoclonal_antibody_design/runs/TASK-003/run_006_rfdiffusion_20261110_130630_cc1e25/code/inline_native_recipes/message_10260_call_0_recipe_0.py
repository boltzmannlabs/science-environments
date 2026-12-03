from sci_tools import terminal
r=terminal("tar -tzf /home/boltzmann10/.sci/cache/scratch/tfold_task003/tFold_test_set.tar.gz | sed -n '1,200p'",timeout=120); print(r['output'])