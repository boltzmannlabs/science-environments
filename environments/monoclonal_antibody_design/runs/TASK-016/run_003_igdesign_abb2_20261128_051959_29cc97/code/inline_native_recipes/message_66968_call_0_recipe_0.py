import json,copy
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
plan=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
old=[next(x for x in plan['stages'] if x['id']==oid) for oid in ['S1_generate_hcdr3','S1_generate_hcdr123','S2_validity_shortlist','S3_predictor_structures','S4_scrmsd_package','S5_wfb_diagnostic']]
newmap={s['id']:s['id']+'_r1' for s in old}
outmap={}
for s in old:
    for o in s['outputs']:
        outmap[o['path']]=o['path'].replace('.csv','_r1.csv').replace('.json','_r1.json').replace('.fasta','_r1.fasta').replace('.md','_r1.md')
for s in old:
    ns=copy.deepcopy(s); ns['id']=newmap[s['id']]
    ns['depends_on']=[newmap.get(d,d) for d in s['depends_on']]
    ns['outputs']=[{'path':outmap[o['path']]} for o in s['outputs']]
    for a in ns['inputs']:
        if a.get('from_stage') in newmap:a['from_stage']=newmap[a['from_stage']]
        if a['path'] in outmap: a['path']=outmap[a['path']]
    ns['parameters']['driver']='task-owned code/stage_driver.py via compatibility entry point'
    f=f'{RUN}/inputs/execution_records/replacement_{ns["id"]}.json'
    write_file(f,json.dumps(ns,indent=2))
    r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage {s["id"]} --file {f} --reason "Corrected command path via registered compatibility driver; identical science and controls, versioned output slots, dependencies remapped consistently."')
    print(s['id'],'->',ns['id'],r.get('exit_code'),str(r.get('output'))[:250])
