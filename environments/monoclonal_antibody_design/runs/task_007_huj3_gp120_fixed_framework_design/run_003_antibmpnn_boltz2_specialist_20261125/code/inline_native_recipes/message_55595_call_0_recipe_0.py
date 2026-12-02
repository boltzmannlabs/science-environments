from sci_tools import terminal
TASK="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
# Look for compute scripts and check reference.md structure
r = terminal(f"""
echo '=== compute scripts anywhere ==='; find {TASK} -name '*pd*' -o -name '*propert*' -o -name '*compute*' -o -name '*valid*' | head -30
echo '=== reference.md ==='; wc -l /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design/reference.md
echo '=== imports check ==='; for f in {TASK}/research/returns/ledger_imports/*.json; do echo "-- $f"; head -c 400 $f; echo; done
""")
print(r["output"][:8000])
