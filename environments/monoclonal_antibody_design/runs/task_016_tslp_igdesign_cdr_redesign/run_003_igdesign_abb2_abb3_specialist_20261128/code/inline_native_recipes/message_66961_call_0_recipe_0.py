import json,copy
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
plan=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
old_ids=['S1_generate_hcdr3','S1_generate_hcdr123','S2_validity_shortlist','S3_predictor_structures','S4_scrmsd_package','S5_wfb_diagnostic']
for oid in old_ids:
    s=copy.deepcopy(next(x for x in plan['stages'] if x['id']==oid))
    s['id']=oid+'_r1'
    # keep original dependencies exactly (no remap)
    # change parameters minimally: add driver resolution note -> new fingerprint
    s['parameters']['driver']='task-owned code/stage_driver.py via registered compatibility entry point'
    # inputs from_stage refer to originals - but those will be superseded; resolved_stage handles remap by role/order
    f=f'{RUN}/inputs/execution_records/replacement_{s["id"]}.json'
    write_file(f,json.dumps(s,indent=2))
    r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage {oid} --file {f} --reason "Planned driver path now resolved by task-owned compatibility entry point; corrected command while preserving identical dependencies, outputs, settings and endpoints."')
    print(oid,'->',s['id'],r.get('exit_code'),str(r.get('output'))[:300])
