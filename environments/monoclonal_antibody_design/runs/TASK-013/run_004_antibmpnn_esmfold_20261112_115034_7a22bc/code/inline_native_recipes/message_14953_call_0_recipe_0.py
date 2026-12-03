import csv, json
R='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign'
with open(f'{R}/shortlist.csv') as f:
    rows=list(csv.DictReader(f))
print('candidate_id,scope,scrmsd_esmfold_Fv_CA_A')
for r in rows:
    print(f"{r['candidate_id']},{r['scope']},{r['scrmsd_esmfold_Fv_CA_A'] or '-'}")
# benchmark comparison: append ESMFold-track rows
esm_bench = [
 ['scRMSD Fv (ESMFold protocol, best candidate)','HCDR3-only','Fv','0.508 A (s063)','~0.4-0.6 A benchmark ESMFold best','computed_new_run','same-predictor protocol: native+candidates folded by ESMFold, Kabsch CA vs native'],
 ['scRMSD Fv (ESMFold protocol, best candidate)','HCDR123','Fv','0.445 A (s015)','(benchmark reports per-predictor; same protocol)','computed_new_run','all 6 candidates < 0.61 A; pLDDT 81.5-83.4'],
]
import csv
with open(f'{R}/benchmark_comparison.csv','a',newline='') as f:
    csv.writer(f).writerows(esm_bench)
print('appended 2 rows to benchmark_comparison.csv')
