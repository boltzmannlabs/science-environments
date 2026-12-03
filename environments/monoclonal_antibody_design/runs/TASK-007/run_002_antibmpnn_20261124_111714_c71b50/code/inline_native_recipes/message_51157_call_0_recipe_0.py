import glob, os, time

# find delegation logs whose task goal mentions task_007 research — search contents
for p in sorted(glob.glob("/home/boltzmann10/.sci/cache/delegation/live/*/task-0.log"), key=os.path.getmtime):
    txt = open(p, errors="replace").read()
    if "task_007" in txt[:3000] and ("monoclonal-research-coordinator" in txt[:3000] or "Research phase coordination" in txt[:3000]):
        print(p, time.strftime("%H:%M:%S", time.localtime(os.path.getmtime(p))), os.path.getsize(p))
