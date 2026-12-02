from sci_tools import read_file
paths=[
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/ENVIRONMENT_SPEC.md",
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/README.md",
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/README.md",
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/README.md",
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/reference.md",
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/README.md",
"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task14_subagent/input_pins.json",
"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/monitor/resource_policy.json"]
for p in paths:
    try:
        r=read_file(p)
        print("\n=====",p," lines:",r.get("total_lines"))
        print(r["content"][:26000])
    except Exception as e:
        print("ERR",p,e)