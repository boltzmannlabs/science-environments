p = "/home/boltzmann10/.sci/cache/delegation/live/deleg_59868313/task-0.log"
import os
print("size:", os.path.getsize(p))
txt = open(p, errors="replace").read()
print(txt[-6000:])
