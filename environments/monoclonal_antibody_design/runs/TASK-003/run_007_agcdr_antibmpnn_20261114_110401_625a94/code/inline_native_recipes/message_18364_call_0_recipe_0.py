# add header note + provenance links to report.md top
r = open('report.md').read()
note = """> Run: run_002 / WF2 backbone-diversified design + screening (task_003_pd1_framework_guided_cdr_design).
> Config: configs/task_003_pd1_framework_guided_cdr_design/run_002.json | Logs: src/.../run_002/logs/
> Per monoclonal.md layout: candidates.csv (115 gate-passing), sequences.fasta, shortlist.csv, metrics.csv,
> benchmark_comparison.csv, structures/ (12 Boltz2 models), raw/ (platform archives + property CSVs).
> run_001 (zero-eligible scaffold routes) and run_003/run_004 (in progress) are separate workflow records.

"""
open('report.md', 'w').write(note + r)
print('annotated')
