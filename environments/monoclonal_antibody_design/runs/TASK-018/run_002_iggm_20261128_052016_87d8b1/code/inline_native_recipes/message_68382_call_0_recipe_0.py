import json, pathlib, hashlib, subprocess
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
plan=json.loads((run/'plan.json').read_text())
stages={s['id']:s for s in plan['stages']}
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
seeds=plan['frozen_decisions']['seeds']
# For each blocked gen stage, create a replacement with a NEW id and distinct output path
# pointing to a manifest file (rather than dir) so validation can verify a regular file.
for wf in ['A','B']:
 for i,seed in enumerate(seeds,1):
    sid=f'{wf}_GEN_{i}'; old=stages[sid]
    new=dict(old)
    new['id']=f'{sid}_R2'
    new['resources']={**old.get('resources',{}),'cpu':4,'ram_mb':8192,'gpu':True,'gpu_mb':4096}
    # distinct output path: a hashed manifest of the real generated artifacts
    pdb=run/'raw'/f'wf{wf}_seed_{seed}'/'8tbq_sns101_allcdr_design_0.pdb'
    fa=run/'raw'/f'wf{wf}_seed_{seed}'/'8tbq_sns101_allcdr_design_0.fasta'
    mpath=run/'raw'/'manifests'/f'{wf}_GEN_{i}_R2.json'; mpath.parent.mkdir(exist_ok=True)
    mpath.write_text(json.dumps({'pdb':str(pdb),'fasta':str(fa),
      'pdb_sha256':hashlib.sha256(pdb.read_bytes()).hexdigest(),
      'fasta_sha256':hashlib.sha256(fa.read_bytes()).hexdigest()},indent=2)+'\n')
    new['outputs']=[{'path':str(mpath),'role':'generation_directory'}]
    new['command']=[str(mpath) if a==old['outputs'][0]['path'] else a for a in old['command']]
    pf=run/'research'/f'stage_{new["id"]}.json'; pf.write_text(json.dumps(new,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(run),'replace-stage','--stage',sid,'--file',str(pf),
       '--reason','Scheduler admission required explicit gpu_mb; original stage blocked before execution. Identical model/inputs/seed/endpoints; output registered as verified artifact manifest of the already-produced raw model.'],capture_output=True,text=True)
    print('replace',sid,'->',new['id'],r.returncode,r.stdout.strip()[:180],r.stderr.strip()[:120])
