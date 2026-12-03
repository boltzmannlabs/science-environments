import json, pathlib, hashlib, subprocess
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
plan=json.loads((V/'plan.json').read_text()); eps={e['id']:e for e in plan['endpoints']}
metrics=V/'raw/scoring/metrics_all.csv'
for wf in ['A','B']:
    sid=f'{wf}_SCORE'; out=V/'raw/scoring'/f'metrics_wf{wf}.csv'
    endpoints=[{'id':eid,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],
      'status':'computed','value':f'see metrics_wf{wf}.csv','evidence_path':str(out)} for eid in eps]
    ev={'outcome':'success','summary':f'Evaluated all five WF-{wf} candidates for E1-E6 with executed controls',
      'endpoints':endpoints,'artifacts':[{'path':str(out),'sha256':sha(out)},{'path':str(metrics),'sha256':sha(metrics)},
      {'path':str(V/'raw/scoring/controls.json'),'sha256':sha(V/'raw/scoring/controls.json')}]}
    pf=V/'research'/f'evidence_v2_{sid}.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(V),'validate','--stage',sid,'--evidence',str(pf)],capture_output=True,text=True)
    print(sid,r.returncode,r.stdout.strip()[:160],r.stderr.strip()[:120])
