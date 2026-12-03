import json, subprocess, os, hashlib, shutil
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(args):
    r=subprocess.run(['python3',LED,'--root',ROOT]+args,capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip()
# copy frozen refs byte-identical into task root
refs={
 '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_015_il36r_igdesign_cdr_redesign/reference.md':'research/frozen_refs/benchmark_reference.md',
 '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_015_il36r_igdesign_cdr_redesign/comparison.md':'research/frozen_refs/benchmark_comparison.md',
 '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_015_il36r_igdesign_cdr_redesign.md':'research/frozen_refs/task_definition.md',
}
os.makedirs(ROOT+'/research/frozen_refs',exist_ok=True)
for src,rel in refs.items():
    shutil.copyfile(src,ROOT+'/'+rel); assert sha(src)==sha(ROOT+'/'+rel)
    print('frozen ref',rel,sha(src)[:12])

workers=[
 ('workflow_scientist_record.json','antibody-workflow-scientist-v2','sa-0-4eeec49b','research'),
 ('benchmark_analyst_record.json','monoclonal-benchmark-analyst','sa-2-fc852691','research'),
 ('evidence_reviewer_record.json','monoclonal-evidence-reviewer-v2','sa-0-45bb9d85','preflight_review'),
]
for fn,worker,nid,phase in workers:
    src=ROOT+'/research/'+fn; d=json.load(open(src))
    arts=[]
    for a in d.get('artifacts',[]):
        p=a.get('path',''); full=p if p.startswith('/') else ROOT+'/'+p
        if not os.path.exists(full): continue
        # repoint outside-root absolute paths to frozen copies
        for orig,rel in refs.items():
            if p==orig: p=rel; full=ROOT+'/'+rel
        if full.startswith(ROOT): relp=os.path.relpath(full,ROOT)
        else: continue
        arts.append({'path':relp,'sha256':sha(full)})
    if not arts: arts=[{'path':'research/'+fn,'sha256':sha(src)}]
    payload={'schema_version':'2.0','task_id':'task_015_il36r_igdesign_cdr_redesign',
      'run_id':'run_001_subagent_20261128T051639Z','native_run_id':nid,'phase':phase,
      'worker':worker,'status':'completed','scientific_execution_performed':False,
      'findings':d['findings'],'artifacts':arts,'blockers':d.get('blockers',[]),'next_action':d.get('next_action','')}
    out=ROOT+'/research/import_'+fn; open(out,'w').write(json.dumps(payload,indent=2))
    rc,msg=run(['import-return','--file',out]); print(worker,rc,msg[:250])
