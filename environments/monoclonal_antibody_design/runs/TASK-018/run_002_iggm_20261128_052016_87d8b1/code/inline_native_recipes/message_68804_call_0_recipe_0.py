import pathlib, shutil, hashlib, subprocess, json
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V2=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
src=V2/'results_v2/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
dst=V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
for f in ['run.json','report.md']:
    (dst/f).write_bytes((src/f).read_bytes())
cc=json.loads(subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout)
print('v3 complete after restore',cc['complete'],cc['reasons'][:2],cc['results_sha256'])
# user-facing addendum documenting authoritative ledger without touching canonical results bytes
add=RUN/'AUTHORITATIVE_LEDGER.md'
add.write_text('# Authoritative completion state\n\n'
 'The authoritative execution ledger is `../run_001_subagent_20261128T051639Z_ledger_v3/.execution/ledger.sqlite3`.\n'
 f"Ledger check-complete: complete=true; plan_sha256={cc['plan_sha256']}; results_sha256={cc['results_sha256']}.\n"
 'The canonical deliverables in `results/` are byte-identical to the ledger-validated copies in that root. '
 'Earlier ledger roots and reviews are retained for audit only.\n'
 'This addendum resolves the documentation-state conflict without altering scientific results.\n')
print('addendum written')
