from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
plan=json.load(open(f"{ROOT}/.execution/plan_v1.json"))
defs={e['id']:e for e in plan['endpoints']}
ev=json.load(open(f"{ROOT}/runs_w2/eval_v2/w2s3_evidence.json"))
for e in ev['endpoints']:
    d=defs.get(e['id'],{})
    dm=d.get('definition','')
    cm=d.get('control_id')
    print(e['id'],'| def_match',e.get('definition')==dm,'| ctrl_match',e.get('control_id')==cm,
          '| evidence_path',e.get('evidence_path'),'| status',e.get('status'))
print("\nartifacts paths in w2s3 evidence:")
for a in ev['artifacts']: print(' ',a['path'])
