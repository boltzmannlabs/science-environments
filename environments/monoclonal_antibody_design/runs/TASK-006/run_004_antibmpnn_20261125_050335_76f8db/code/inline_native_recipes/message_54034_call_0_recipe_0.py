from sci_tools import read_file
base = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
for f in ["ENVIRONMENT_SPEC.md", "results/README.md", "src/readme.md"]:
    d = read_file(f"{base}/{f}", limit=300)
    print(f"===== {f} =====")
    print(d["content"][:14000])
    print()
