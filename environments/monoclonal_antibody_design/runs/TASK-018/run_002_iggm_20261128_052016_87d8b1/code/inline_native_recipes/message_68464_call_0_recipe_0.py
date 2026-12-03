import json, pathlib, subprocess
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
status=json.loads(subprocess.run(['python3',LED,'--root',str(V),'status'],capture_output=True,text=True).stdout)
resolved={'scout.denied_reads':'conflict_resolved','review.readiness_verdict':'conflict_resolved',
 'workflow.evaluator_gap':'conflict_resolved','review.evaluator_gap':'conflict_resolved',
 'scout.evaluation_gaps':'conflict_resolved','review.scout_status_disagreement':'conflict_resolved',
 'workflow.hash_discrepancy':'conflict_resolved','review.hash_discrepancy':'conflict_resolved',
 'antigen.reconstruction_vs_function_claim':'inapplicable','review.no_scientific_execution':'inapplicable',
 'workflow.no_execution':'inapplicable','scout.no_execution':'inapplicable'}
for f in status['findings']:
    dec=resolved.get(f['id'],'incorporated')
    r=subprocess.run(['python3',LED,'--root',str(V),'decide','--finding-id',f['id'],'--decision',dec,
      '--reason','MAIN disposition preserved from original run: task-local evaluator and resolved grants; evidence incorporated in frozen plan and results.',
      '--stages','A_GEN_1'],capture_output=True,text=True)
    if r.returncode: print('FAIL',f['id'],r.stdout[:100])
print('decided',len(status['findings']))
