import json, csv
import statistics as st
S = json.load(open('run_5bv7_diffab/runs23_metrics_summary.json'))
for k in ['diffab_grafted_n32','antibmpnn_fixedbb_n32']:
    p = S[k]
    print(f"== {k} (n={p['n']}) ==")
    for m in ['AAR H3','CAAR H3','RMSD(CA) CDRH3','RMSD(CA) CDRH3 aligned','TMscore','LDDT','DockQ']:
        if m in p:
            print(f"  {m:24s} mean {p[m]['mean']:.4f}  sd {p[m]['std']:.4f}  max {p[m]['max']:.4f}")
# frozen rank-1 numbers
d1 = json.load(open('run_5bv7_diffab/scored_diffab/metrics_per_candidate.json'))[0]
a1 = json.load(open('run_5bv7_diffab/scored_antibmpnn/metrics_per_candidate.json'))[0]
print('\nrank-1 diffab:', {k: round(d1[k],4) for k in ['AAR H3','CAAR H3','RMSD(CA) CDRH3','TMscore','LDDT','DockQ']})
print('rank-1 antibmpnn:', {k: round(a1[k],4) for k in ['AAR H3','CAAR H3','DockQ']})
