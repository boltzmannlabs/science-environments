from sci_tools import terminal
TASK="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
r = terminal(f"cat {TASK}/research/ER002_digest_reconciliation.json")
print(r["output"][:5000])
