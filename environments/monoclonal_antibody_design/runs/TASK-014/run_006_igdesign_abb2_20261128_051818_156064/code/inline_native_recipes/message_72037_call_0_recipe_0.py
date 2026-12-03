from sci_tools import read_file
paths=[
"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/phase_packet.json",
"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/research_intake.md",
"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/prior-bundle-manifest.json"]
for p in paths:
    r=read_file(p)
    print("\n========== ",p," lines",r.get("total_lines")," ==========")
    print(r["content"][:40000])