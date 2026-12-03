import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
(V/'.execution').mkdir(parents=True,exist_ok=True)
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
# init with same required outputs from original task meta
meta=json.loads(RUN/'.execution/ledger.sqlite3'.read_bytes() and '{}') if False else json.loads(subprocess.run(['python3','-c',"import sqlite3,json;c=sqlite3.connect('"+str(RUN/'.execution/ledger.sqlite3')+"');print(c.execute(\"select value from meta where key='task'\").fetchone()[0])"],capture_output=True,text=True).stdout)
r=subprocess.run(['python3',LED,'--root',str(V),'init','--task-id',meta['task_id'],'--task-file',meta['task_file']]+sum([['--required-output',o] for o in meta['required_outputs']],[]),capture_output=True,text=True)
print('init',r.returncode,r.stdout.strip()[:200])
# build plan with manual stages (from original plan), outputs must exist under this V root.
# Use symlinks? ledger requires files inside root. Copy manifests/scoring/results references via copies.
import shutil
for rel in ['plan.json','shortlist_rule.json','run_config.json']:
    if (RUN/rel).exists(): shutil.copy2(RUN/rel,V/rel)
for d in ['raw','inputs','research','results','code','checkpoints']:
    src=RUN/d; dst=V/d
    if src.is_dir() and not dst.exists():
        shutil.copytree(src,dst,symlinks=True)
print('copied workspace refs')
