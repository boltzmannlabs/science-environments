import json, pathlib, hashlib, subprocess
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
seeds=[20261128,20261129,20261130,20261131,20261132]
for wf in ['A','B']:
 for i,seed in enumerate(seeds,1):
    sid=f'{wf}_GEN_{i}_R2'; d=run/'raw'/f'wf{wf}_seed_{seed}'
    pdb=d/'8tbq_sns101_allcdr_design_0.pdb'; fa=d/'8tbq_sns101_allcdr_design_0.fasta'
    log=d/'execution.log'
    def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
    # endpoints must match frozen definitions exactly and point to verified evidence
    plan=json.loads((run/'plan.json').read_text())
    eps={e['id']:e for e in plan['endpoints']}
    endpoints=[]
    for eid in ['E1_AAR','E2_RMSD','E3_CONTACTS','E4_CLASHES','E5_GEOMETRY','E6_ELIGIBILITY']:
        endpoints.append({'id':eid,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],
          'status':'computed','value':f'see metrics.csv for {wf}{i}','evidence_path':str(run/'raw/scoring/metrics_all.csv')})
    ev={'outcome':'success','summary':f'IgGM {wf} seed {seed}: generated one paired VH/VL-antigen complex model; scored in main evaluator',
        'endpoints':endpoints,'artifacts':[
          {'path':str(run/'raw/manifests'/f'{wf}_GEN_{i}_R2.json'),'sha256':sha(run/'raw/manifests'/f'{wf}_GEN_{i}_R2.json')},
          {'path':str(pdb),'sha256':sha(pdb)},{'path':str(fa),'sha256':sha(fa)},
          {'path':str(log),'sha256':sha(log)},
          {'path':str(run/'raw/scoring/metrics_all.csv'),'sha256':sha(run/'raw/scoring/metrics_all.csv')}]}
    pf=run/'research'/f'evidence_{sid}.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(run),'validate','--stage',sid,'--evidence',str(pf)],capture_output=True,text=True)
    print('validate',sid,r.returncode,r.stdout.strip()[:180],r.stderr.strip()[:120])
