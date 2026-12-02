import json, subprocess, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
# Import repair leaf returns (verbatim findings) with on-disk hashes (resolved disputes: computed digests authoritative)
leaves=[
 ('tool_scout_qualification_task15_20261128T140500Z.json','antibody-tool-scout-v2','sa-0-30d7d87a','research'),
 ('tool_scout_followup_record_20261128T143000Z.json','antibody-tool-scout-v2','sa-0-066a1fa4','research'),
 ('bench_analyst_record_20261128T140000Z.json','monoclonal-benchmark-analyst','sa-1-eec60c21','research'),
 ('workflow_scientist_repair_record_20261128T150000Z.json','antibody-workflow-scientist-v2','sa-0-6feec16d','research'),
 ('evidence_reviewer_preflight_record_20261128T140858Z.json','monoclonal-evidence-reviewer-v2','sa-0-bf2c78c9','preflight_review'),
]
D=ROOT+'/research/qualification/'
for fn,worker,nid,phase in leaves:
    src=D+fn
    if not os.path.exists(src): print('MISSING',fn); continue
    d=json.load(open(src))
    findings=d.get('findings',[])
    payload={'schema_version':'2.0','task_id':'task_015_il36r_igdesign_cdr_redesign',
      'run_id':'run_001_subagent_20261128T051639Z','native_run_id':nid,'phase':phase,
      'worker':worker,'status':'completed','scientific_execution_performed':False,
      'findings':findings,'artifacts':[{'path':'research/qualification/'+fn,'sha256':sha(src)}],
      'blockers':d.get('blockers',[]),'next_action':d.get('next_action',d.get('recommendation',''))}
    out=ROOT+'/research/qualification/import_'+fn; open(out,'w').write(json.dumps(payload,indent=2))
    rc,msg=run(['import-return','--file',out]); print(worker,nid,'findings',len(findings),'rc',rc,msg[:150])
