from sci_tools import read_file
for p in [
 "/home/boltzmann10/MONOCLONAL_SUBAGENT/completion_push_20261125T112101Z/task6_subagent/recovery.json",
]:
    d=read_file(p)
    print(f"===== {p} =====")
    print(d["content"][:12000])
