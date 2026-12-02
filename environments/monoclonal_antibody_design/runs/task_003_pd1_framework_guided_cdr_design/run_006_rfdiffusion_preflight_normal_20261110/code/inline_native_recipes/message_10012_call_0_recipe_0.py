from pathlib import Path
import csv,json,datetime
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
task='task_003_pd1_framework_guided_cdr_design'; run='20261110_local_proteinmpnn_boltz2'; d=base/'results'/task/run
metrics=json.load((d/'metrics.json').open())
print('metrics keys',metrics.keys())
print('candidate table:')
for r in csv.DictReader((d/'candidates.csv').open()): print(r)
# create task-only audit
rows=[
('PD-1 virtual-screening AUROC','0.76','745-antibody panel; 27 positives; higher is better','Not computed','unresolved','Original labelled panel, negative/positive definitions and score orientation are absent. A single candidate cannot yield AUROC.'),
('PD-1 top-1% enrichment factor','7.41','Same 745-antibody panel; 2 positives among 7 selected','Not computed','unresolved','Original panel and exact ranking score are absent. Candidate ipTM is not the benchmark score.'),
('PD-1 designed-antibody discrimination AUROC','0.95','Separate tFold design-campaign analysis','Not computed','unresolved','Campaign labels and evaluation protocol are absent.'),
('Epitope-informed CDR-H3 AAR','0.317','SAbDab-22-DesignAb aggregate; reconstruction metric','Not computed on benchmark dataset','unresolved','Exact dataset release, mask, split and scoring implementation are absent.'),
('Candidate-level Boltz2 complex confidence','No published candidate-level benchmark value','H965 individual values are not the paper AUROC/AAR metrics','H965 ipTM 0.878; cand2 0.760; cand9 0.671; cand11 0.652','candidate_level_only','Useful matched local control comparison, but not comparable to the four published aggregate metrics.'),
]
md=['# Task 003 Benchmark Metric Audit — PD-1 Framework-Guided CDR Design','',f'Generated: {datetime.datetime.now(datetime.timezone.utc).isoformat()}','', 'Only task 003 is included in this audit. Other antibody-design tasks are intentionally excluded.','', 'Benchmark source: `benchmark/monoclonal_antibody_design/task_003_pd1_framework_guided_cdr_design.md`, based on the tFold PD-1 study (PMC12815924).','', '| Metric | Published benchmark | Scope/method | Current task result | Status | Limitation |','|---|---|---|---|---|---|']
for r in rows: md.append('| '+' | '.join(r)+' |')
md += ['', '## Current task execution boundary','', '- The historical local run contains 20 CDR-H3 designs, with 3 candidates structurally evaluated and retained in the current result package.', '- The pending six-CDR Boltzmann platform run was not submitted because partial-upload approval timed out.', '- Therefore no newly generated platform candidate can be assigned to the published tFold aggregate metrics.', '', '## Conclusion','', '**The four published benchmark metrics are not reproduced for task 003.** This is a data/protocol limitation, not a zero score. The available candidate-level Boltz2 values are reported separately and must not be interpreted as AUROC, enrichment or AAR.']
(d/'evidence/task003_benchmark_metric_audit.md').write_text('\n'.join(md)+'\n')
with (d/'evidence/task003_benchmark_metric_audit.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['metric','published_value','scope_method','current_result','status','limitation']); w.writerows(rows)
print('written',d/'evidence/task003_benchmark_metric_audit.md')