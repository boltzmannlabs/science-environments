import pathlib, json, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
src=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
dst=V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
# sync corrected files; then check ledger snapshot unchanged (file hashes only matter via evidence)
for f in ['run.json','report.md']:
    (dst/f).write_bytes((src/f).read_bytes())
print('synced; complete:',subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout.strip()[:400])
print('user results:',{f:sha(src/f)[:12] for f in sorted(p.name for p in src.iterdir() if p.is_file())})
print('monitor:',json.loads((RUN/'monitor/latest.json').read_text())['completion'])
