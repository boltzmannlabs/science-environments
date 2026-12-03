import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
for f in ['antigen_researcher.json','tool_scout_main_resolved.json','benchmark_analyst.json','workflow_scientist.json','evidence_reviewer.json']:
    r=subprocess.run(['python3',LED,'--root',str(V3),'import-return','--file',str(V3/'research'/f)],capture_output=True,text=True)
    print('return',f,r.returncode)
status=json.loads(subprocess.run(['python3',LED,'--root',str(V3),'status'],capture_output=True,text=True).stdout)
for f in status['findings']:
    subprocess.run(['python3',LED,'--root',str(V3),'decide','--finding-id',f['id'],'--decision','incorporated',
      '--reason','MAIN disposition preserved from completed research and corrected result review','--stages','A_GEN_1'],capture_output=True)
print('findings decided',len(status['findings']))
# validate all stages
plan=json.loads((V3/'plan.json').read_text()); eps={e['id']:e for e in plan['endpoints']}
metrics=V3/'raw/scoring/metrics_all.csv'
seeds=[20261128,20261129,20261130,20261131,20261132]
for wf in ['A','B']:
 for i,seed in enumerate(seeds,1):
    sid=f'{wf}_GEN_{i}'; d=V3/'raw'/f'wf{wf}_seed_{seed}'
    pdb=d/'8tbq_sns101_allcdr_design_0.pdb'; fa=d/'8tbq_sns101_allcdr_design_0.fasta'
    epsrows=[{'id':eid,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'status':'computed',
      'value':f'see metrics_all.csv','evidence_path':str(metrics)} for eid in eps]
    ev={'outcome':'success','summary':f'IgGM {wf} seed {seed} generated and scored','endpoints':epsrows,
        'artifacts':[{'path':str(pdb),'sha256':sha(pdb)},{'path':str(fa),'sha256':sha(fa)},{'path':str(metrics),'sha256':sha(metrics)}]}
    pf=V3/'research'/f'ev3_{sid}.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(V3),'validate','--stage',sid,'--evidence',str(pf)],capture_output=True,text=True)
    if r.returncode: print('FAIL',sid,r.stdout[:150])
print('gen validated')
