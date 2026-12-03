from sci_tools import read_file
for path in [
    "/home/boltzmann10/MONOCLONAL_SUBAGENT/input_recovery_20261125T070113Z/task6_subagent/checkpoint.json",
    "/home/boltzmann10/MONOCLONAL_SUBAGENT/input_recovery_20261125T070113Z/recovery_context.json",
]:
    d = read_file(path)
    print(f"===== {path} =====")
    print(d["content"])
    print()
