import json, pathlib, hashlib, csv
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
SRC=BASE/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
# workflow.md and run.yaml
(SRC/'workflow.md').write_text((RUN/'report_template.md').read_text()+'\nImplementation: code/evaluate_candidates.py, code/assemble_results.py, code/run_generations.sh.\n')
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
(SRC/'run.yaml').write_text(json.dumps({
 'task_id':'task_018_iggm_paired_cdr_sequence_structure_codesign','run_id':'run_001_subagent_20261128T051639Z',
 'state':'executed','lineage':'new independent run; distinct from earlier 8FSJ-target run_002',
 'config_path':'configs/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z.json',
 'results_manifest':{f:sha(RES/f) for f in ['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']}},indent=2)+'\n')
(SRC/'inputs/execution_records/full_config.json').write_text((RUN/'run_config.json').read_text())
(SRC/'inputs/execution_records/tool_details.json').write_text(json.dumps({
 'generator':{'tool':'IgGM design.py','revision':'06abc563b3fc8c7ea020543add16b69b6f8a1c8d','shim':'explicit seed + structure-init amendment from earlier run_002, code hash eb90b8b6'},
 'evaluator':{'tool':'MAIN evaluate_candidates.py','version':'v1','hash':sha(SRC/'code/evaluate_candidates.py')},
 'ledger':{'runtime':'ledger.py','root':str(RUN/'.execution')}},indent=2)+'\n')
(SRC/'logs/agent_scientist_log.md').write_text('# Agent-Scientist log\n\nResearch hierarchy dispatched via antibody-specialist-v2 (lead sa-0-d94a3c2f); five leaf receipts imported. Plan frozen 12 stages, 64 findings decided. Ten generation jobs executed under shared GPU lock; one transient OOM retried with chunk_size 16. Evaluation and packaging executed in MAIN.\n')
(SRC/'logs/execution_summary.md').write_text('# Execution summary\n\nGenerated 10 candidate models (5 plain IgGM, 5 framework-prior). Evaluated E1-E6 for each. All candidates failed E6 native-CDR-length compliance; no eligible candidate. Report, tables, structures and raw scoring retained in results package.\n')
(SRC/'inputs/saved_artifacts.csv').write_text('path,sha256\n'+''.join(f'{p.relative_to(RUN)},{sha(p)}\n' for p in sorted(RUN.glob('inputs/*')) if p.is_file()))
print('source package written')
