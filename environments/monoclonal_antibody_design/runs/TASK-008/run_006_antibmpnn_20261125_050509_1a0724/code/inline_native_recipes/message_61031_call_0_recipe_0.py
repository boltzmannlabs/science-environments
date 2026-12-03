from sci_tools import terminal
import json
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
o=terminal(f'{PY} {LEDGER} --root {ROOT} check-complete')
cc=json.loads(o['output'])
print('plan_sha256:',cc['plan_sha256'])
print('results_sha256:',cc['results_sha256'])
print('reasons:',cc['reasons'])
# Build review receipt
receipt={
 'worker':'monoclonal-evidence-reviewer-v2',
 'run_id':'sa-0-38f5b309',
 'native_run_id':'sa-0-38f5b309',
 'phase':'result_review',
 'verdict':'accept_with_notes',
 'plan_sha256':cc['plan_sha256'],
 'results_sha256':cc['results_sha256'],
 'unresolved_required':[],
 'artifacts':[{'path':'research/final_result_review_v2.json','sha256':'b8d9bb57342932b38cbd8d7cb09615b63bd1c6f39a921f2b2d8f9fe60fadc2cf'}]
}
json.dump(receipt,open(ROOT/'.execution/review_receipt.json','w'),indent=2)
o2=terminal(f'{PY} {LEDGER} --root {ROOT} record-review --file {ROOT}/.execution/review_receipt.json')
print('record-review:',o2['output'])
o3=terminal(f'{PY} {LEDGER} --root {ROOT} check-complete')
print('check-complete after review:',o3['output'])
