from sci_tools import read_file
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/"
for p in [base+"monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign.md", base+"ENVIRONMENT_SPEC.md"]:
    r=read_file(p)
    print("\n===== ",p," lines:",r.get("total_lines"))
    print(r["content"][:30000])