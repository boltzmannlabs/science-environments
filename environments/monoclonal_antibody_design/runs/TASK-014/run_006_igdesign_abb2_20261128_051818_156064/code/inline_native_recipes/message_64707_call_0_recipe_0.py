from sci_tools import read_file, search_files
roots=["/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design", "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z"]
for root in roots:
    print("=== root",root)
    for pat in ["ENVIRONMENT_SPEC.md","README.md","reference.md","input_pins.json","resource_policy.json","STATE.md","ledger.json"]:
        res=search_files(pat, target="files", path=root, limit=30)
        print(pat, res.get("matches",res))
