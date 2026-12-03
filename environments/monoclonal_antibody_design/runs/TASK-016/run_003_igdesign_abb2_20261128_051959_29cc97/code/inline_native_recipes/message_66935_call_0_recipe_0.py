import json,copy
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
plan=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
old_ids=['S1_generate_hcdr3','S1_generate_hcdr123','S2_validity_shortlist','S3_predictor_structures','S4_scrmsd_package','S5_wfb_diagnostic']
newmap={oid:oid+'_v2' for oid in old_ids}
for oid in old_ids:
    s=copy.deepcopy(next(x for x in plan['stages'] if x['id']==oid))
    s['id']=newmap[oid]
    s['command']=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python',f'{RUN}/code/stage_driver.py',s['id']]
    # distinct versioned outputs
    s['outputs']=[{'path':o['path'].replace('.csv','_v2.csv').replace('.json','_v2.json').replace('.fasta','_v2.fasta').replace('.md','_v2.md')} for o in s['outputs']]
    # remap dependencies
    s['depends_on']=[newmap.get(d,d) for d in s['depends_on']]
    for a in s['inputs']:
        if a.get('from_stage') in newmap: a['from_stage']=newmap[a['from_stage']]
        if a['path'].endswith('_v2.csv') or a['path'].endswith('_v2.json') or a['path'].endswith('_v2.fasta'): pass
        # remap old output paths in inputs
        for x,y in newmap.items():
            oldstage=next(z for z in plan['stages'] if z['id']==x)
            for o in oldstage['outputs']:
                op=o['path']; np=op.replace('.csv','_v2.csv').replace('.json','_v2.json').replace('.fasta','_v2.fasta').replace('.md','_v2.md')
                if a['path']==op: a['path']=np
    f=f'{RUN}/inputs/execution_records/replacement_{s["id"]}.json'
    write_file(f,json.dumps(s,indent=2))
    r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage {oid} --file {f} --reason "Corrected local command to task-owned driver before execution; identical science, versioned output slots."')
    print(oid,'->',s['id'],r.get('exit_code'),str(r.get('output'))[:300])
print('NEWMAP',json.dumps(newmap))
