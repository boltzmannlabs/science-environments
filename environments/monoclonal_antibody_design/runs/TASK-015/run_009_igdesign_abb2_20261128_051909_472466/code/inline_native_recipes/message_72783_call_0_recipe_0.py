import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for f in ['antigen_research_record.json','tool_scout_record.json','benchmark_audit_record.json','workflow_portfolio_record.json','evidence_preflight_record.json']:
    p=PHASE+'/research/'+f
    if not os.path.exists(p): print('MISSING',f); continue
    d=json.load(open(p))
    print(f,sha(p)[:12],'findings',len(d.get('findings',[])),'worker',d.get('worker'))
