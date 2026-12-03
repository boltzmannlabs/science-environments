import pathlib, shutil, subprocess, json
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
raw=src/'raw'; raw.mkdir(exist_ok=True)
pilot=pathlib.Path('/home/boltzmann10/.sci/cache/scratch/iggm_pilot_task018_v4')
d=raw/'wfA_seed_20261128'; d.mkdir(exist_ok=True)
for f in pilot.glob('8tbq_sns101_allcdr_design_0.*'):
    if not (d/f.name).exists(): shutil.copy2(f,d/f.name)
cmd=['env','-u','PYTHONPATH','-u','PYTHONHOME','/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin/python',
     str(src/'code/evaluate_candidates.py'),'--native',str(src/'inputs/native_cdr_sequences.json'),'--outdir',str(raw/'scoring')]
r=subprocess.run(cmd,capture_output=True,text=True)
print('rc',r.returncode); print(r.stdout[-1000:]); print(r.stderr[-2000:])
