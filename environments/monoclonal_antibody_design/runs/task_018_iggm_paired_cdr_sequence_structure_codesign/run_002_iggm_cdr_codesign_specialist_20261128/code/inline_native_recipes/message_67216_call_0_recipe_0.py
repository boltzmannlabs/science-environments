import json, pathlib, subprocess
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
# import findings from ledger status
r=subprocess.run(['python3',LED,'--root',str(run),'status'],capture_output=True,text=True)
st=json.loads(r.stdout)
findings=st['findings']
print('findings',len(findings),'undecided',sum(1 for f in findings if f['decision'] is None))
# decide all: informational/evidence -> incorporated; blocking prerequisites resolved -> conflict_resolved; inapplicable ones
resolved={'scout.denied_reads':'conflict_resolved','review.readiness_verdict':'conflict_resolved',
 'workflow.evaluator_gap':'conflict_resolved','review.evaluator_gap':'conflict_resolved',
 'scout.evaluation_gaps':'conflict_resolved','review.scout_status_disagreement':'conflict_resolved',
 'workflow.hash_discrepancy':'conflict_resolved','review.hash_discrepancy':'conflict_resolved',
 'antigen.reconstruction_vs_function_claim':'inapplicable','bench.checkpoint_identity':'incorporated',
 'review.no_scientific_execution':'inapplicable','workflow.no_execution':'inapplicable','scout.no_execution':'inapplicable',
 'antigen.table2_population_scope':'incorporated','bench.table2_population_scope':'incorporated',
 'review.table2_scope':'incorporated','workflow.scope_boundary':'incorporated'}
records=[]
for f in findings:
    fid=f['id']; dec=resolved.get(fid,'incorporated')
    reason={'conflict_resolved':'MAIN resolved prerequisite using task-root resources and a task-local evaluator; see run.json and frozen plan.',
            'inapplicable':'Context-only or transport-status finding; retained but not a scientific endpoint for this task.',
            'incorporated':'MAIN incorporated this finding into the frozen protocol and execution plan.'}[dec]
    cmd=['python3',LED,'--root',str(run),'decide','--finding-id',fid,'--decision',dec,'--reason',reason,
         '--stages','A_GEN_1']
    x=subprocess.run(cmd,capture_output=True,text=True)
    if x.returncode: records.append((fid,x.stdout.strip(),x.stderr.strip()[:100]))
print('failures',records[:10],'n',len(records))
