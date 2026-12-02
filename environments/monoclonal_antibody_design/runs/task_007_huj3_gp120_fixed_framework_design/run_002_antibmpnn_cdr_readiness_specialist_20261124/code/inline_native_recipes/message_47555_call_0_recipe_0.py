base = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z"
for f in ["README.md", "SETUP_CLARIFICATION.txt", "RESOURCE_COORDINATION.txt"]:
    print("="*20, f, "="*20)
    print(open(f"{base}/{f}").read()[:3500])
    print()
