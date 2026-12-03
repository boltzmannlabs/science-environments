import json, pathlib, hashlib, subprocess, shutil
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
V3.mkdir(parents=True,exist_ok=True)
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
# initialize from the exact original required_outputs metadata
import sqlite3
meta=json.loads(sqlite3.connect(RUN/'.execution/ledger.sqlite3').execute("select value from meta where key='task'").fetchone()[0])
r=subprocess.run(['python3',LED,'--root',str(V3),'init','--task-id',meta['task_id'],'--task-file',meta['task_file']]+sum([['--required-output',o] for o in meta['required_outputs']],[]),capture_output=True,text=True)
print('init',r.returncode)
# copy current authoritative workspace + corrected results
for d in ['raw','inputs','research','results','code','checkpoints']:
    src=RUN/d; dst=V3/d
    if src.is_dir() and not dst.exists(): shutil.copytree(src,dst,symlinks=True)
# use the v2 plan (manual stages) but correct PACK outputs to canonical relative paths
plan=json.loads((BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2/plan.json').read_text())
RES=V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
files=['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
for s in plan['stages']:
    if s['id']=='PACK': s['outputs']=[{'path':str(RES/f),'role':f} for f in files]
    # rewrite all paths from _ledger_v2 to _ledger_v3
    s2=json.dumps(s).replace('_ledger_v2','_ledger_v3'); s.clear(); s.update(json.loads(s2))
plan['stages']=[json.loads(json.dumps(s).replace('_ledger_v2','_ledger_v3')) for s in plan['stages']]
(V3/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V3),'import-plan','--file',str(V3/'plan.json')],capture_output=True,text=True)
print('plan',r.returncode,r.stdout.strip()[:250],r.stderr.strip()[:200])
