from sci_tools import read_file
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/repair_packet.json"
r=read_file(p)
print("lines",r.get("total_lines"))
print(r["content"][:30000])