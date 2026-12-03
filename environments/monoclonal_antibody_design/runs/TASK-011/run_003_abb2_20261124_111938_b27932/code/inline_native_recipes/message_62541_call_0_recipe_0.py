import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research/phase1_workflow_portfolio_v1.json'
d=json.load(open(p))
print('keys:',list(d))
def walk(o,depth=0):
    if depth>3: return
    if isinstance(o,dict):
        for k,v in o.items():
            if k in ('id','name','workflow_id','status','feasible','objective','verdict'):
                print('  '*depth, k,'=',str(v)[:130])
            walk(v,depth+1)
    elif isinstance(o,list):
        for x in o[:20]: walk(x,depth+1)
walk(d)
