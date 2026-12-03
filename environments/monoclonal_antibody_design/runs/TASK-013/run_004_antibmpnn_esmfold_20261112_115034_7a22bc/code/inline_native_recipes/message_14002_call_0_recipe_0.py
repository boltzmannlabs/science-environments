import csv
from statistics import mean, median

p = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign/evidence/reference/Eculizumab-C5.csv'
rows = list(csv.DictReader(open(p)))
print("columns:", list(rows[0].keys()))
print("\nrow counts by Method:", {m: sum(1 for r in rows if r['Method']==m) for m in set(r['Method'] for r in rows)})
print("row counts by HCDRs Designed:", {m: sum(1 for r in rows if r['HCDRs Designed']==m) for m in set(r['HCDRs Designed'] for r in rows)})
