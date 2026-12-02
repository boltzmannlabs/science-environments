from sci_tools import terminal
r=terminal("tar -tzf /home/boltzmann10/.sci/cache/scratch/tfold_task003/tFold_test_set.tar.gz | grep -E 'cdr|design' | sed -n '1,240p'",timeout=120); print(r['output'])