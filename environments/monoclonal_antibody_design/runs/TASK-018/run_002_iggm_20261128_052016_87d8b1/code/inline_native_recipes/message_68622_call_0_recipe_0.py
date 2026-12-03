import pathlib, hashlib, json, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
src=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
dst=V/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
for f in ['run.json','report.md']:
    (dst/f).write_bytes((src/f).read_bytes())
# re-validate PACK with updated bytes (invalidate first is for completed stages; use invalidate->replace chain)
r=subprocess.run(['python3',LED,'--root',str(V),'invalidate','--stage','PACK','--reason','NEWREV-02/07 documentation correction: authoritative ledger v2 narrative and stale self-hash in run.json/report.md; no numeric science changed'],capture_output=True,text=True)
print('invalidate',r.returncode,r.stdout.strip()[:220],r.stderr.strip()[:150])
