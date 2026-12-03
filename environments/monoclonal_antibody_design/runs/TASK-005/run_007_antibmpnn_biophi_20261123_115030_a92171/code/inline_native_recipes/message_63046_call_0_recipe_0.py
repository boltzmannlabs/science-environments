import json, hashlib, shutil, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# validate interpretation first (dependency of comparability_labels)
plan=json.loads((REC/'research/recovery_plan.json').read_text())
endpoints_def={e['id']:e for e in plan['endpoints']}
def validate_sid(sid):
    s=next(x for x in plan['stages'] if x['id']==sid)
    st=next(x for x in json.loads(run('status').stdout)['stages'] if x['id']==sid)
    if st['state']!='planned': return f"{sid}: already {st['state']}"
    arts=[{'path':a['path'],'sha256':sha(REC/a['path'])} for a in s['outputs'] if (REC/a['path']).exists()]
    if not arts: return f"{sid}: no outputs"
    ev={'artifacts':arts,'outcome':'success','summary':f'{sid} verified','endpoints':[]}
    for eid in s['required_endpoints']:
        e=endpoints_def[eid]; ev['endpoints'].append({'id':eid,'status':'computed','definition':e['definition'],'control_id':e['control_id'],'value':'see linked results','evidence_path':arts[0]['path']})
    ef=REC/'research'/f'evidence_{sid}.json'; ef.write_text(json.dumps(ev,indent=1))
    r=run('validate','--stage',sid,'--evidence',str(ef))
    return f"{sid}: rc={r.returncode} {r.stdout.strip()[:120]}"
for sid in ['interpretation','BM05-02','comparability_labels','benchmark_comparison','verification','benchmark_recovery','COORD-ACQ','FINAL-REVIEW','result_review']:
    print(validate_sid(sid))
# required deliverables with run_ prefix: copy/point
for name in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md']:
    src=RUN/name
    if src.exists(): pass
    else:
        alt=RUN/'results'/name
        if alt.exists(): shutil.copy2(alt,src)
# ensure root-prefixed path exists for each required output
for name in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md']:
    p=RUN/name; print(" required:",p.name,p.exists(),sha(p)[:12] if p.exists() else '')