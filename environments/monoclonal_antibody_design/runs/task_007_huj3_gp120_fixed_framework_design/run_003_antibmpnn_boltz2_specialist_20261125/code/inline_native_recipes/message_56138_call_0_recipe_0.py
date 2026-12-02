from sci_tools import terminal
import csv, json, hashlib
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
RES=ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
# Direct re-verification: parent row values, control, self-test, deltas from CSV
rows=list(csv.DictReader(open(RES/"property_predictions.csv")))
print("CSV rows:",len(rows),"types:",{r['row_type'] for r in rows})
parent=[r for r in rows if r['row_type']=='parent']
print("parent scopes:",[(r['scope_id'],r['pd1'],r['pd2'],r['pd3']) for r in parent])
print("parent deltas all zero:",all(float(r['d_pd1'])==0 and float(r['d_pd2'])==0 and float(r['d_pd3'])==0 for r in parent))
cand=[r for r in rows if r['row_type']=='candidate']
print("candidate rows:",len(cand),"unique cands:",len(set(r['candidate_id'] for r in cand)))
print("all computed:",all(r['missing_status']=='computed' for r in rows))
print("scopes present:",sorted(set(r['scope_id'] for r in rows)))
# verify shortlist
sh=list(csv.DictReader(open(RES/"shortlist.csv")))
print("shortlist rows:",len(sh),"per graph:",{g:sum(1 for x in sh if x['graph']==g) for g in ['G1','G2','G3']})
