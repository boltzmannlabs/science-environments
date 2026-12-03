from sci_tools import terminal
import subprocess
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
for f in ["ENVIRONMENT_SPEC.md","README.md","src/readme.md","results/README.md"]:
    r = terminal(f"cat {base}/{f}")
    print(f"========== {f} ==========")
    print(r["output"][:7000])
    print()
