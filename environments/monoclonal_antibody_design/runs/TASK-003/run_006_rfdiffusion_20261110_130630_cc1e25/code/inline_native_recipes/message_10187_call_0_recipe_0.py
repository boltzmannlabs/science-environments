from pathlib import Path
import json,csv,datetime
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
# Explicit metric inventory transcribed from the four task-specific benchmark files.
rows=[
# task2
('task_002_pdl1_epitope_targeted_scfv_design','H5 predicted-versus-experimental global C-alpha RMSD','1.25 Å','H5 individual PD-L1 complex; Germinal prediction vs cryo-EM PDB 35TL / EMDB EMD-77181','14.942 Å','partially_comparable','Boltz-2 protocol differs from Germinal generator; value exists in evidence/metrics.json'),
('task_002_pdl1_epitope_targeted_scfv_design','PD-L1 scFv designs passing computational filters','470 designs','Germinal PD-L1/IL3 campaign yield','20 generated; 10 evaluated; 5 shortlisted','not_comparable','Different campaign size and filter protocol; not a candidate-quality metric'),
('task_002_pdl1_epitope_targeted_scfv_design','CDR identity to known sequences','~40%; <52%','Dataset-level PD-L1/IL3 novelty analysis','Candidate-level CDR3-H identity 6.9–27.6% retained','partially_comparable','Different population and identity implementation'),
('task_002_pdl1_epitope_targeted_scfv_design','Interface similarity (IS)','≤0.2','Paper/database-defined structural novelty metric','Not reproduced','unresolved','Exact database and IS algorithm unavailable'),
# task3
('task_003_pd1_framework_guided_cdr_design','PD-1 virtual-screening AUROC','0.76','745 antibodies; 27 positives','Not computed','unresolved','Original labelled panel and score orientation unavailable'),
('task_003_pd1_framework_guided_cdr_design','PD-1 top-1% enrichment factor','7.41','Same 745-antibody panel; 2 positives among 7 selected','Not computed','unresolved','Original labelled panel unavailable'),
('task_003_pd1_framework_guided_cdr_design','PD-1 designed-antibody discrimination AUROC','0.95','Separate design-campaign analysis','Not computed','unresolved','Campaign labels and score definition unavailable'),
('task_003_pd1_framework_guided_cdr_design','Epitope-informed CDR-H3 AAR','0.317','SAbDab-22-DesignAb aggregate','Not computed','unresolved','Exact dataset, mask and reconstruction protocol unavailable'),
# task4
('task_004_lcat_reference_fab_cdrh3_reconstruction','AAR','0.4234 ± 0.1334','AbFlow 60-case RAbD aggregate, Table 1','task004_sample9/sample1/sample6: 0.4737','partially_comparable','Single 5BV7 case vs aggregate'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','CAAR','0.2824 ± 0.2037','AbFlow 60-case RAbD aggregate, Table 1','task004_sample9/sample1/sample6: 0.5714','partially_comparable','Single 5BV7 case vs aggregate'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','TM-score','0.9736 ± 0.0090','AbFlow 60-case aggregate, Table 1','Existing task values: W5 0.0; W1 values use separate loop protocol','partially_comparable','Alignment/atom protocol differs and short-loop TM is unstable'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','lDDT','0.8522 ± 0.0216','AbFlow 60-case aggregate, Table 1','Existing Boltz2 confidence-like values 97.81–98.90; not lDDT','unresolved','pLDDT/confidence is not reference-comparison lDDT'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','RMSD','8.25 ± 4.55 Å','AbFlow 60-case aggregate, Table 1','W5 sample9 6.456 Å framework-aligned; W1 7.448 Å loop-aligned','partially_comparable','Different protocols and aggregate scope'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','DockQ','0.423 ± 0.161','AbFlow 60-case aggregate, Table 1','sample9 0.537; sample1 0.539; sample6 0.506','partially_comparable','Open-source DockQ reproduced, but only one 5BV7 case'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','Multi-CDR RMSD H1/H2/H3','0.63 / 0.55 / 1.83 Å','Separate Table 2 multi-CDR evaluation','Not applicable to current CDR-H3-only task','not_applicable','Different task scope'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','Multi-CDR RMSD L1/L2/L3','0.64 / 0.25 / 0.65 Å','Separate Table 2 multi-CDR evaluation','Not applicable to current CDR-H3-only task','not_applicable','Different task scope'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','Full-atom RMSD','1.102 Å','Separate Table 2 full-atom evaluation','Not computed under Table 2 protocol','unresolved','Exact full-atom protocol not executed'),
('task_004_lcat_reference_fab_cdrh3_reconstruction','Full-atom TM-score / lDDT / DockQ','0.9707 / 0.8151 / 0.431','Separate Table 2 full-atom evaluation','Not computed under Table 2 protocol','unresolved','Different evaluation track'),
# task5
('task_005_gal3bp_glycan_aware_interface_refinement','Unique reference-complex interactions','161','Paper reference Gal-3BP/scaffold complex','Our reference: 32 residue pairs under local definition','not_comparable','Different construct and interaction definition'),
('task_005_gal3bp_glycan_aware_interface_refinement','Unique Mut1-complex interactions','165','Paper Mut1 comparison','No Mut1/paper-equivalent construct','unresolved','Mut1 and exact study system unavailable'),
('task_005_gal3bp_glycan_aware_interface_refinement','Hydrogen-bond share','~67%','Paper E1 interaction analysis','Our static proxy: 1.31–4.98%','not_comparable','Different contact/trajectory definition'),
('task_005_gal3bp_glycan_aware_interface_refinement','Interface RMSD selection boundary','5 Å','Three heated-MD replicas; threshold, not mean','Not run','unresolved','No matched MD system or replicas'),
('task_005_gal3bp_glycan_aware_interface_refinement','Mut1 interface-stability outcome','No replica exceeded 5 Å','Three heated simulations','Not run','unresolved','No matched MD replicas'),
('task_005_gal3bp_glycan_aware_interface_refinement','E1 glycan-associated ΔSASA','2.9 Å²','Paper E1 epitope and glycan model','34.2 Å² approximate BACK-domain model','not_comparable','Exact E1 mapping/glycan model unavailable'),
('task_005_gal3bp_glycan_aware_interface_refinement','E2 glycan-associated ΔSASA','7.0 Å²','Paper E2 epitope','Not computed','unresolved','Exact E2 mapping unavailable'),
('task_005_gal3bp_glycan_aware_interface_refinement','Global glycan-associated SASA reduction','~1,299 Å²','Whole-antigen paper glycan system','Not computed','unresolved','Exact antigen/glycan system unavailable'),
]
# CSV audit
out=base/'results/benchmark_metric_coverage_audit.csv'
with out.open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['task_id','metric','benchmark_value','benchmark_scope','our_result','status','reason']); w.writerows(rows)
# Markdown audit
md=['# Benchmark Metric Coverage Audit — Tasks 002–005','',f'Generated: {datetime.datetime.now(datetime.timezone.utc).isoformat()}','', 'Status meanings: `reproduced` = same endpoint and protocol; `partially_comparable` = a result exists but scope/protocol differs; `not_comparable` = values cannot be interpreted as the same endpoint; `unresolved` = required data/tool/protocol is unavailable; `not_applicable` = benchmark track is outside the task scope.','']
for task in sorted(set(r[0] for r in rows)):
 md.append(f'## {task}'); md.append(''); md.append('| Metric | Benchmark | Our result | Status | Reason |'); md.append('|---|---|---|---|---|')
 for r in rows:
  if r[0]==task: md.append(f'| {r[1]} | {r[2]} | {r[4]} | `{r[5]}` | {r[6]} |')
 md.append('')
md += ['## Bottom line','',f'- Total benchmark metrics audited: **{len(rows)}**.',f'- Reproduced exactly: **{sum(r[5]=="reproduced" for r in rows)}**.',f'- Partially comparable: **{sum(r[5]=="partially_comparable" for r in rows)}**.',f'- Not comparable: **{sum(r[5]=="not_comparable" for r in rows)}**.',f'- Unresolved: **{sum(r[5]=="unresolved" for r in rows)}**.',f'- Not applicable to the task scope: **{sum(r[5]=="not_applicable" for r in rows)}**.','', 'The full per-task reports contain the tool and configuration details. No unresolved metric was assigned an estimated value.']
(base/'results/BENCHMARK_METRIC_COVERAGE_AUDIT.md').write_text('\n'.join(md)+'\n')
print('audit rows',len(rows))
