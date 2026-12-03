import json, pathlib, hashlib, subprocess
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
# validate generation stages with their produced PDB+FASTA files
for wf in ['A','B']:
 for i,seed in enumerate([20261128,20261129,20261130,20261131,20261132],1):
    sid=f'{wf}_GEN_{i}'; d=run/'raw'/f'wf{wf}_seed_{seed}'
    pdb=d/'8tbq_sns101_allcdr_design_0.pdb'; fa=d/'8tbq_sns101_allcdr_design_0.fasta'
    if not pdb.exists(): print(sid,'MISSING'); continue
    ev={'endpoints':{'E1_AAR':sha(fa)},'artifacts':[
       {'path':str(pdb),'sha256':sha(pdb),'role':'generated_structure'},
       {'path':str(fa),'sha256':sha(fa),'role':'generated_sequence'},
       {'path':str(d/'execution.log'),'sha256':sha(d/'execution.log'),'role':'execution_log'}]}
    ep=run/f'evidence_{sid}.json'; ep.write_text(json.dumps(ev,indent=2)+'\n')
    r=subprocess.run(['python3',LED,'--root',str(run),'validate','--stage',sid,'--evidence',str(ep)],capture_output=True,text=True)
    print(sid,r.returncode,r.stdout.strip()[:180],r.stderr.strip()[:100])
