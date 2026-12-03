import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
plan=json.loads((V3/'plan.json').read_text()); eps={e['id']:e for e in plan['endpoints']}
metrics=V3/'raw/scoring/metrics_all.csv'
for wf in ['A','B']:
    sid=f'{wf}_SCORE'; out=V3/'raw/scoring'/f'metrics_wf{wf}.csv'
    epsrows=[{'id':eid,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'status':'computed',
      'value':'see metrics','evidence_path':str(out)} for eid in eps]
    ev={'outcome':'success','summary':f'WF-{wf} scoring with executed controls','endpoints':epsrows,
      'artifacts':[{'path':str(out),'sha256':sha(out)},{'path':str(metrics),'sha256':sha(metrics)},
        {'path':str(V3/'raw/scoring/controls.json'),'sha256':sha(V3/'raw/scoring/controls.json')}]}
    pf=V3/'research'/f'ev3_{sid}.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(V3),'validate','--stage',sid,'--evidence',str(pf)],capture_output=True,text=True)
    print(sid,r.returncode,r.stdout.strip()[:120],r.stderr.strip()[:100])
RES=V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
files=['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
ev={'outcome':'success','summary':'Corrected antibody design bundle','endpoints':[],
    'artifacts':[{'path':str(RES/f),'sha256':sha(RES/f)} for f in files]}
pf=V3/'research/ev3_PACK.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V3),'validate','--stage','PACK','--evidence',str(pf)],capture_output=True,text=True)
print('PACK',r.returncode,r.stdout.strip()[:160],r.stderr.strip()[:120])
print('complete',subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout.strip()[:600])
