from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {run}/evaluation/assemble_bundle.py", timeout=120)
print(out["output"][:2000])
# Show shortlist branches
out = terminal(f"python3 -c \"import csv; r=list(csv.DictReader(open('{run}/bundle/shortlist.csv'))); [print(x['campaign'],x['rank'],x['candidate_id'],x['branch']) for x in r]\"", timeout=30)
print(out["output"][:1500])
