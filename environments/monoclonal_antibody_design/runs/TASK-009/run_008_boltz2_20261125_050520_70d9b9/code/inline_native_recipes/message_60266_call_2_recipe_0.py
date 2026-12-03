from sci_tools import read_file
for p in ["/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/research/final_return.json",
          "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/research/research_handoff.json"]:
    r=read_file(p)
    print("="*30, p)
    print(r["content"][:6000])
