from sci_tools import read_file, terminal
# Read results/src/configs READMEs
for p in [
 "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/README.md",
 "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/readme.md",
]:
    try:
        r=read_file(p, limit=40)
        print("="*30, p)
        print(r["content"][:1800])
    except Exception as e:
        print(p, "ERR", e)
