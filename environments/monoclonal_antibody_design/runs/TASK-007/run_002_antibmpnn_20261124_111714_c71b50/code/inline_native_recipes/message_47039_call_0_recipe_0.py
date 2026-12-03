import json
for f in ["native-launch.json", "command.txt"]:
    p = f"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/launch/{f}"
    try:
        print("==", f, "==")
        print(open(p).read()[:1200])
    except Exception as e:
        print("ERR", e)
print("== controller.json ==")
print(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json").read()[:1500])
