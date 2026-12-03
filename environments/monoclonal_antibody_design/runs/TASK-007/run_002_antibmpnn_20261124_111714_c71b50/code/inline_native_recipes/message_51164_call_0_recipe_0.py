for p in ["/home/boltzmann10/.sci/cache/delegation/live/deleg_e313f098/task-0.log", "/home/boltzmann10/.sci/cache/delegation/live/deleg_5ff18ea4/task-0.log"]:
    print("="*30, p)
    txt = open(p, errors="replace").read()
    print(txt[:900])
    print("...")
    print(txt[-1200:])
