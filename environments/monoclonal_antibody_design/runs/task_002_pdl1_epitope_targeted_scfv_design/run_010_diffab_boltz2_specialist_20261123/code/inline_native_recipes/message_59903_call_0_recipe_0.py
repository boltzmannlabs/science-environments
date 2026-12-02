import json
for p in ['research/antigen_researcher/antigen_reaffirmation_closure_v1.json','pdl1_results/benchmark_reaffirmation_closure_v1.json','research/tool_scout_reaffirmation_closure_v1.json']:
    d=json.load(open(p))
    print('===',p,'===')
    for k in ('schema_version','task_id','run_id','phase','worker','leaf_role','native_run_id','parent_native_run_id','parent_session_id','status','scientific_execution_performed','frozen_source_record','frozen_source_record_sha256'):
        print(' ',k,'=',d.get(k))
    print('  findings count:',len(d.get('findings',[])))
    print('  artifacts:',len(d.get('artifacts',[])))
