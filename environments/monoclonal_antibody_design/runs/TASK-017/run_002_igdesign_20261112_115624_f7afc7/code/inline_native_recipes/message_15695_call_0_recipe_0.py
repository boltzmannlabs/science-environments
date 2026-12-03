from sci_tools import terminal
out = terminal(
 'R=/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/results/tnfrsf9_results; '
 'echo "=== files ==="; ls -la $R; '
 'echo "=== shortlist scrmsd cols ==="; python3 -c "import csv; rows=list(csv.DictReader(open(\'$R/shortlist.csv\'))); print(len(rows),\'rows\'); print([ (r[\'scope\'],r[\'rank\'],r[\'af2_scrmsd_hcdr3\']) for r in rows if r[\'af2_scrmsd_hcdr3\']][:12])"; '
 'echo "=== benchmark rows ==="; python3 -c "import csv; rows=list(csv.DictReader(open(\'$R/benchmark_comparison.csv\'))); print(len(rows),\'rows\'); from collections import Counter; print(Counter(r[\'metric_type\'] for r in rows))"; '
 'echo "=== metrics.json scrmsd keys ==="; python3 -c "import json; m=json.load(open(\'$R/metrics.json\')); print(list(m[\'metrics\'][\'scrmsd\'].keys())); print(\'candidates:\', len(m[\'metrics\'][\'scrmsd\'][\'executed\'][\'candidates\']))"; '
 'echo "=== report sections ==="; grep -n "^#" $R/report.md', timeout=60)
print(out["output"])
