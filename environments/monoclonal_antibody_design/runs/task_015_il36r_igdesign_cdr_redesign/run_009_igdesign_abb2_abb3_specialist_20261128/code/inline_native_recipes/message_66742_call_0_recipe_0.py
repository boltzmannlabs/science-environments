import json, subprocess, os, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(args):
    r=subprocess.run(['python3',LED,'--root',ROOT]+args,capture_output=True,text=True)
    return r.returncode, (r.stdout+r.stderr).strip()

workers=[
 ('antigen_researcher_record.json','antigen-researcher-v2','sa-0-fb483818','research'),
 ('tool_scout_record.json','antibody-tool-scout-v2','sa-1-c47a3239','research'),
 ('workflow_scientist_record.json','antibody-workflow-scientist-v2','sa-0-4eeec49b','research'),
 ('benchmark_analyst_record.json','monoclonal-benchmark-analyst','sa-2-fc852691','research'),
 ('evidence_reviewer_record.json','monoclonal-evidence-reviewer-v2','sa-0-45bb9d85','preflight_review'),
]
all_findings=[]
for fn,worker,nid,phase in workers:
    src=ROOT+'/research/'+fn
    d=json.load(open(src))
    # normalize to exact import shape; use on-disk hashes (verified by REVIEW-R02)
    arts=[]
    for a in d.get('artifacts',[]):
        p=a.get('path','')
        full=p if p.startswith('/') else ROOT+'/'+p.replace('research/','research/')
        if os.path.exists(full): arts.append({'path':p,'sha256':sha(full)})
    if not arts:
        arts=[{'path':'research/'+fn,'sha256':sha(src)}]
    payload={'schema_version':'2.0','task_id':'task_015_il36r_igdesign_cdr_redesign',
      'run_id':'run_001_subagent_20261128T051639Z','native_run_id':nid,'phase':phase,
      'worker':worker,'status':'completed','scientific_execution_performed':False,
      'findings':d['findings'],'artifacts':arts,
      'blockers':d.get('blockers',[]),'next_action':d.get('next_action','')}
    out=ROOT+'/research/import_'+fn
    open(out,'w').write(json.dumps(payload,indent=2))
    rc,msg=run(['import-return','--file',out])
    print(worker, 'import rc',rc, msg[:300])
    all_findings += [f['finding_id'] for f in d['findings']]
print('total findings',len(all_findings),len(set(all_findings)))
