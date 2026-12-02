import hashlib, csv, json
from pathlib import Path
ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
TID = 'task_003_pd1_framework_guided_cdr_design'; RID = 'run_004_diffab_igdesign_comparison'
S = ENV/'src'/TID/RID; R = ENV/'results'/TID/RID
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# refresh inventories after all files exist (incl. run.json, figures copy in code/)
arts = [{'path': str(p.relative_to(ENV)), 'role': 'result', 'bytes': p.stat().st_size, 'sha256': sha(p)}
        for p in sorted(R.rglob('*')) if p.is_file()]
with open(S/'inputs'/'saved_artifacts.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['path','role','bytes','sha256']); w.writeheader(); w.writerows(arts)
files = [{'path': str(p.relative_to(ENV)), 'bytes': p.stat().st_size, 'sha256': sha(p)}
         for base in [S, R] for p in sorted(base.rglob('*')) if p.is_file()]
with open(S/'inputs'/'execution_records'/'run_files.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(files)
print('final inventories: artifacts', len(arts), 'files', len(files))
print('=== ENVIRONMENT_SPEC contract check ===')
checks = {
 'configs/<task_id>/<run_id>.json': (ENV/'configs'/TID/f'{RID}.json').is_file(),
 'src/workflow.md': (S/'workflow.md').is_file(),
 'src/run.yaml': (S/'run.yaml').is_file(),
 'src/code/': (S/'code').is_dir() and len(list((S/'code').glob('*')))>0,
 'src/inputs/saved_artifacts.csv': (S/'inputs'/'saved_artifacts.csv').is_file(),
 'src/inputs/execution_records/full_config.json': (S/'inputs'/'execution_records'/'full_config.json').is_file(),
 'src/inputs/execution_records/tool_details.json': (S/'inputs'/'execution_records'/'tool_details.json').is_file(),
 'src/inputs/execution_records/run_files.csv': (S/'inputs'/'execution_records'/'run_files.csv').is_file(),
 'src/inputs/execution_records/observable_events.jsonl': (S/'inputs'/'execution_records'/'observable_events.jsonl').is_file(),
 'src/logs exactly 2 files': len([p for p in (S/'logs').iterdir()])==2,
 'results/run.json': (R/'run.json').is_file(),
 'results/report.md': (R/'report.md').is_file(),
 'results/candidates.csv': (R/'candidates.csv').is_file(),
 'results/shortlist.csv': (R/'shortlist.csv').is_file(),
 'results/sequences.fasta (env name for designed seqs)': (R/'designed_sequences.fasta').is_file(),
 'results/metrics.csv': (R/'metrics.csv').is_file(),
 'results/benchmark_comparison.csv': (R/'benchmark_comparison.csv').is_file(),
 'results/structures/': (R/'structures').is_dir() and len(list((R/'structures').glob('*.cif')))==10,
 'results/raw/': (R/'raw').is_dir() and len(list((R/'raw').glob('*')))>0,
 'benchmark figures run004': (ENV/'benchmark'/'monoclonal_antibody_design'/TID/'figures'/'results_comparison_run004.png').is_file(),
}
for k, v in checks.items(): print(('PASS ' if v else 'FAIL ') + k)
print('ALL PASS' if all(checks.values()) else 'DEFECTS REMAIN')