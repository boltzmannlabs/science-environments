import json, pathlib, hashlib, subprocess
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
plan=json.loads((V/'plan.json').read_text()); eps={e['id']:e for e in plan['endpoints']}
seeds=[20261128,20261129,20261130,20261131,20261132]
metrics=V/'raw/scoring/metrics_all.csv'; msha=sha(metrics)
for wf in ['A','B']:
 for i,seed in enumerate(seeds,1):
    sid=f'{wf}_GEN_{i}'; d=V/'raw'/f'wf{wf}_seed_{seed}'
    pdb=d/'8tbq_sns101_allcdr_design_0.pdb'; fa=d/'8tbq_sns101_allcdr_design_0.fasta'
    endpoints=[{'id':eid,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],
      'status':'computed','value':f'see {metrics.name} candidate {wf}{i}','evidence_path':str(metrics)} for eid in eps]
    ev={'outcome':'success','summary':f'IgGM {wf} seed {seed}: paired VH/VL-antigen complex generated and scored',
      'endpoints':endpoints,'artifacts':[{'path':str(pdb),'sha256':sha(pdb)},{'path':str(fa),'sha256':sha(fa)},
      {'path':str(metrics),'sha256':msha}]}
    pf=V/'research'/f'evidence_v2_{sid}.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(V),'validate','--stage',sid,'--evidence',str(pf)],capture_output=True,text=True)
    print('validate',sid,r.returncode,r.stdout.strip()[:150],r.stderr.strip()[:100])
