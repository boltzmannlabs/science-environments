import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
# import 5 leaf returns (from V-copied research records)
for f in ['antigen_researcher.json','tool_scout_main_resolved.json','benchmark_analyst.json','workflow_scientist.json','evidence_reviewer.json']:
    p=V/'research'/f
    if not p.exists():
        import shutil; shutil.copy2(RUN/'research'/f,p)
    r=subprocess.run(['python3',LED,'--root',str(V),'import-return','--file',str(p)],capture_output=True,text=True)
    print(f,r.returncode,r.stdout.strip()[:120],r.stderr.strip()[:100])
