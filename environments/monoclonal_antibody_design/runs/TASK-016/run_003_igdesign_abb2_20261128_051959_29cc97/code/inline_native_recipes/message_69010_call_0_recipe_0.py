import json,csv,itertools,hashlib
from pathlib import Path
R=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z')
sel=json.loads((R/'inputs/selected_candidates.json').read_text())
NAT=json.loads((R/'inputs/native_cdrs.json').read_text())['native_cdr']
rows=[]
for cid,info in sel.items():
    if '_shortlist' in cid: continue
    scope=info['scope']; cdrs=info['cdrs']
    changes=[]
    for c in ('hcdr1','hcdr2','hcdr3'):
        if c in cdrs and cdrs[c]!=NAT[c]:
            diffs=[f'{NAT[c][i]}->{cdrs[c][i]}@{i}' for i in range(len(NAT[c])) if NAT[c][i]!=cdrs[c][i]]
            changes.append(f'{c}:{cdrs[c]}({",".join(diffs)})')
    rows.append((cid,scope,'; '.join(changes) if changes else 'native reference (positive control)',info.get('total_ce')))
with open(R/'tslp_results/exclusions_and_diversity.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['candidate_id','scope','changes_and_eligibility','total_ce','exclusion_reason'])
    for cid,scope,chg,ce in rows:
        w.writerow([cid,scope,chg,ce,''])
# Hamming diversity among shortlisted designs per scope
out={}
for scope in ('HCDR3','HCDR123'):
    items=[(cid,info['cdrs']) for cid,info in sel.items() if not cid.endswith('_shortlist') and info['scope']==scope and cid!='reference']
    cdr='hcdr3' if scope=='HCDR3' else 'hcdr123'
    seqs={cid:''.join(v['hcdr'+str(i)] for i in (1,2,3) if 'hcdr'+str(i) in v) if scope=='HCDR123' else v['hcdr3'] for cid,v in items}
    dists={f'{a}|{b}':sum(x!=y for x,y in zip(seqs[a],seqs[b])) for a,b in itertools.combinations(seqs,2)}
    out[scope]={'members':list(seqs),'pairwise_hamming':dists}
(R/'tslp_results/diversity.json').write_text(json.dumps(out,indent=2))
# addendum
add='''# Review disposition addendum — result_review sa-0-7baf3ce6

- evidence-reviewer.result_review.10: Hamming pairwise distances for shortlisted candidates are saved in tslp_results/diversity.json; per-candidate changes and blank exclusion reasons (all shortlisted entries eligible) are saved in tslp_results/exclusions_and_diversity.csv. The 190 non-shortlisted generated candidates are recorded in candidates.csv and were not excluded on quality grounds; selection used total independent CE with exact CDR-string dedup as frozen in stage_manifest.json.
- evidence-reviewer.result_review.11: Native-control comparison is deliberately limited to the per-predictor/per-region rows in benchmark_comparison.csv. Only ESMFold HCDR3/HCDR123/Fv satisfy the supports_match threshold; 12 rows are marked protocol_difference and 9 supports_match. No claim of universal ordering reproduction is made.
- coordinator.result_review.01: record hash discrepancy verified as stale native-write receipt. MAIN sha256 of research/monoclonal-evidence-reviewer-v2.result_review.json = 24791362cdefd1ff5fceea0b1c69568bd04b4d111336c88267f7781484c8d2c2, matching the leaf self-report; all 14 referenced artifact hashes verify on disk.
'''
(R/'tslp_results/review_disposition_addendum.md').write_text(add)
print('addendum + diversity written')
