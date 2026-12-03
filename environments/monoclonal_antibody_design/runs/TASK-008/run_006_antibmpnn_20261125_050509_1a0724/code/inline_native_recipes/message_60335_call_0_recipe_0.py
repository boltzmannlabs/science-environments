from pathlib import Path
import csv, json, hashlib
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
def rcsv(p): return list(csv.DictReader(open(p)))

# s02 in run1 candidates.csv
c1=rcsv(R1/'candidates.csv')
print("=== run1 candidates for s02 ===")
for r in c1:
    if r['candidate_id']=='cet_008_r1_s02':
        for k,v in r.items(): print(f"  {k}: {v[:120] if isinstance(v,str) else v}")
print("\n=== all candidate ids + n_mutations + scfv sha12 ===")
for r in c1:
    h=hashlib.sha256(r['scfv'].encode()).hexdigest()[:12] if 'scfv' in r else '?'
    print(r['candidate_id'], 'n_mut=',r['n_mutations'],'cdr_rec=',r['cdr_recovery'],'full_rec=',r['full_recovery'],'sha12_col=',r.get('sha256_12'),'calc_sha12=',h)

# raw antibmpnn_results.csv
print("\n=== raw antibmpnn_results.csv header + s02 rows ===")
p=R1/'raw/antibmpnn_out/antibmpnn_results.csv'
rows=rcsv(p)
print('n rows',len(rows),'cols',list(rows[0].keys()) if rows else None)
for r in rows[:3]:
    print({k:(str(v)[:80]) for k,v in r.items()})
