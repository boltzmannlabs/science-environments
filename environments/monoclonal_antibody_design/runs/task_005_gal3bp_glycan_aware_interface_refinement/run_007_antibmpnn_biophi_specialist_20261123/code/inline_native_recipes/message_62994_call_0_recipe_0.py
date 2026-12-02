import json, hashlib, csv, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# read new humanness CSV
hrows=list(csv.DictReader(open(RUN/'results/humanness_panel.csv')))
# Build corrected benchmark_comparison.csv: source-reported paper / preserved local / new humanness kept separate
OUT=RUN/'results'
cols=['arm','metric','value','value_class','basis','comparability','source','note']
rows=[]
# new humanness rows
for r in hrows:
    rows.append({'arm':r['arm'],'metric':'OASis_humanness_conservative_min_percentile','value':r['conservative_min_percentile'],
      'value_class':'new_computed','basis':'executed_in_recovery','comparability':'within_panel_only',
      'source':str((OUT/'oasis_receipt.json').relative_to(RUN)),
      'note':f"heavy={r['heavy_oasis_percentile']},light={r['light_oasis_percentile']}; paired_delta={r['paired_delta_vs_CTRL_REF']}; sequence-population descriptor NOT immunogenicity"})
# source-reported paper values (verbatim from issue report/paper, separate)
paper={'unique_interactions_ref':161,'unique_interactions_mut1':165,'hbond_share_pct':67,'boundary_A':5,
       'md_replicas':3,'e1_dsasa_A2':2.9,'e2_dsasa_A2':7.0,'global_dsasa_A2':1299}
for k,v in paper.items():
    rows.append({'arm':'published','metric':k,'value':v,'value_class':'source_reported','basis':'published_paper',
      'comparability':'not_comparable','source':'Costa AHS et al Comput Biol Med 204 (2026) 111550; issue_report BM05-03/04',
      'note':'paper value; NOT reproduced by local computation'})
# comparability labels
labels=json.loads((OUT/'comparability_labels.json').read_text())
for k,v in labels.items():
    rows.append({'arm':'n/a','metric':k,'value':v['label'],'value_class':'label','basis':'recovery_interpretation',
      'comparability':'not_comparable','source':'results/comparability_labels.json','note':v['reason']})
with open(OUT/'benchmark_comparison.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(rows)

# metrics.json: recovery summary, preserving prior values by reference hash
metrics={'recovery_run':'run_001_antibmpnn_interface_refinement',
 'task_id':'task_005_gal3bp_glycan_aware_interface_refinement',
 'prior_validated_metrics':{'path':'../../results/metrics.json','sha256':sha(ORIG/'results/metrics.json'),'status':'PRESERVED_UNCHANGED'},
 'new_humanness':{'status':'COMPUTED','definition':'BioPhi OASis 1.0.11 kabat/kabat threshold10 conservative-min of paired chains',
   'panel':hrows,'claim_boundary':'sequence-population descriptor, NOT experimental immunogenicity'},
 'paper_comparison':{'status':'SOURCE_REPORTED_ONLY','values':paper,'reproduction':'NOT_ACHIEVED'},
 'comparability':labels,
 'unavailable':['exact paper Mut1 complex coordinates','conformational free-energy landscape','experimental affinity/function/immunogenicity']}
(OUT/'metrics.json').write_text(json.dumps(metrics,indent=1))
# shortlist: rank by conservative-min humanness (within-panel only, descriptive)
srt=sorted([r for r in hrows if r['arm'].startswith('G3BP')],key=lambda r:-float(r['conservative_min_percentile']))
with open(OUT/'shortlist.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['rank','arm','conservative_min_percentile','paired_delta_vs_CTRL_REF','note'])
    for i,r in enumerate(srt,1): w.writerow([i,r['arm'],r['conservative_min_percentile'],r['paired_delta_vs_CTRL_REF'],'descriptive within-panel humanness only; no affinity claim'])
# report
report=f"""# Task005 benchmark recovery — run_001 (2026-11-26)

Scope: BM05-01/02 humanness endpoint on the frozen 7-arm panel; BM05-03/04 comparability label repairs. No E2 scope creep. No MD/SASA/generation re-run. Mut1 never regenerated or ranked.

## Executed
- BioPhi OASis 1.0.11, kabat/kabat, min-percent-subjects=10 (tool label 'relaxed'), DB gzip md5 {receipt_md5 if (receipt_md5:=json.loads((OUT/'oasis_receipt.json').read_text())['oasis_db']['gzip_md5']) else ''} reverified, 14 chain records / 7 arms, rc=0 under shared RAM lock. Output results/oasis_humanness.xlsx sha256 {sha(OUT/'oasis_humanness.xlsx')}.
- Per-chain percentiles retained; conservative min of VH/VL used; paired delta vs CTRL-REF same run. See results/humanness_panel.csv.

## Comparability
- BM05-03: paper L58D-Lys187 salt bridge = 50% GaMD occupancy; local Mut1 pose has A58(D)-C169(K) at 44.89 A (nearest Lys NZ 19.6 A). Study coordinates not deposited. Paper values source-reported only; local within-panel matched comparison preserved. not_comparable.
- BM05-04: local GBn2 300K short MD vs paper heated hMD 310-390K; local Man5GlcNAc2 proxy vs paper GlycoSHIELD poly-LacNAc. not_comparable_to_paper; 0.0 A2 E1 dSASA is a proxy-floor artifact, not biology.

## Boundaries
OASis percentile is a sequence-population descriptor, not experimental immunogenicity. Germline identity is an orthogonal descriptor, not humanness. No paper reproduction claimed. All prior validated metrics preserved by hash reference.

Artifacts: results/{{benchmark_comparison.csv, metrics.json, shortlist.csv, oasis_humanness.xlsx, oasis_receipt.json, humanness_panel.csv, comparability_labels.json}}.
"""
(RUN/'report.md').write_text(report)
print("bundle files:",[(p.name,sha(p)[:12]) for p in sorted(OUT.iterdir()) if p.is_file()])
print("report written")