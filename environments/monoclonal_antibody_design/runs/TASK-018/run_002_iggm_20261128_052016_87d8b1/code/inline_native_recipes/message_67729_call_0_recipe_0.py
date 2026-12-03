import csv, pathlib, json
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
BENCH=BASE/'benchmark/monoclonal_antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign'
BENCH.mkdir(parents=True,exist_ok=True)
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
rows=list(csv.DictReader((RES/'benchmark_comparison.csv').open()))
aar={r['region']:r for r in rows if r['endpoint']=='AAR'}
rmsd={r['region']:r for r in rows if r['endpoint']=='backbone_RMSD'}
lines=['# Comparison: VISTA / SNS-101 six-CDR reconstruction',
 '', 'Run group: `run_001_subagent_20261128T051639Z`. Two branches: WF-A plain IgGM co-design and WF-B IgGM with a reference framework-only backbone prior. Five fixed seeds per branch.',
 '', '## Amino-acid recovery (per CDR)', '', '| CDR | Paper IgGM, SAb-2023H2-Ab (source-reported) | New 8TBQ, run_001 (computed, n=10) |', '|---|---:|---:|']
for c in ['H1','H2','H3','L1','L2','L3']:
    lines.append(f"| {c} | {aar[c]['value']} | {aar[c+'x'] if False else [r['value'] for r in rows if r['endpoint']=='AAR' and r['region']==c and r['source'].startswith('computed')][0]} |")
lines+=['','## Backbone RMSD (per CDR, Å)','','| CDR | Paper IgGM, SAb-2023H2-Ab (source-reported) | New 8TBQ, run_001 (computed, N/CA/C framework fit) |','|---|---:|---:|']
for c in ['H1','H2','H3','L1','L2','L3']:
    v=[r['value'] for r in rows if r['endpoint']=='backbone_RMSD' and r['region']==c and r['source'].startswith('computed')][0]
    lines.append(f"| {c} | {[r['value'] for r in rows if r['endpoint']=='backbone_RMSD' and r['region']==c and r['source'].startswith('paper')][0]} | {v} |")
lines+=['', '## Interpretation','',
 'Paper values are ICLR 2025 Table 2 population aggregates over 60 SAb-2023H2-Ab antibodies and are not thresholds for this case. The new values are single-case measurements from ten generated models and are not a reproduction of that population or a significance test.',
 'All ten candidates failed E6 native-CDR-length compliance (zero framework edits, but altered CDR lengths), so none is eligible as a native-length reconstruction. Framework-fit RMSD ranged ~2.2–43 Å; the best framework fits occurred in WF-B seeds 20261130/31. This is a valid negative result for the tested configuration, not evidence that six-CDR reconstruction is impossible.',
 'IgGM emits N/CA/C but no O atoms; the declared N/CA/C/O RMSD was computed on the common N/CA/C triple, a recorded deviation. 8TBQ held-out status is unverified. Structural recovery does not establish SNS-101 pH-selective binding.',
 '', 'Figure: `figures/task018_run001_cdr_aar.png` compares per-CDR source-reported and computed recovery.', '']
(BENCH/'comparison.md').write_text('\n'.join(lines))
# figure
try:
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    cdrs=['H1','H2','H3','L1','L2','L3']
    paper=[0.740,0.644,0.360,0.750,0.743,0.635]
    comp=[float([r['value'] for r in rows if r['endpoint']=='AAR' and r['region']==c and r['source'].startswith('computed')][0]) for c in cdrs]
    fig,ax=plt.subplots(figsize=(7,4))
    x=np.arange(6); w=0.35
    ax.bar(x-w/2,paper,w,label='Paper IgGM (SAb-2023H2-Ab, source-reported)')
    ax.bar(x+w/2,comp,w,label='8TBQ run_001 (computed, n=10)')
    ax.set_xticks(x); ax.set_xticklabels(cdrs); ax.set_ylabel('AAR (fraction)'); ax.set_ylim(0,1)
    ax.set_title('Task 018: per-CDR amino-acid recovery — separate scopes')
    ax.legend(fontsize=8); fig.tight_layout()
    (BENCH/'figures').mkdir(exist_ok=True)
    fig.savefig(BENCH/'figures/task018_run001_cdr_aar.png',dpi=150)
    print('figure saved')
except Exception as e:
    print('figure failed',e)
print('comparison.md written')
