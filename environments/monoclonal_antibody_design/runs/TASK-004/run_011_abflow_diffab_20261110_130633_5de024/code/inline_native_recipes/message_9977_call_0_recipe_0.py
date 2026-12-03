from pathlib import Path
import csv,json,re
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
task='task_004_lcat_reference_fab_cdrh3_reconstruction';run='20261111_lcat_cdrh3_multworkflow'
b=base/'benchmark/monoclonal_antibody_design'/f'{task}.md';r=base/'results'/task/run
print('benchmark_sections=',re.findall(r'^## (.+)$',b.read_text(),re.M))
print('benchmark_file=',b)
with (r/'benchmark_comparison.csv').open(newline='') as f: rows=list(csv.DictReader(f))
print('comparison_rows=',len(rows))
for x in rows:
 print('|',x.get('metric'),'| published=',x.get('published_value'),'| executed=',x.get('executed_value'),'| comparability=',x.get('comparability'))
val=json.loads((r/'evidence/validation.json').read_text())['validation'];print('validation=',val['validation_status'],'issues=',val['issues'])
dq=json.loads((r/'evidence/dockq_task004.json').read_text());print('dockq_results=',[(Path(x['model']).name,x['dockq'],x['fnat'],x['irms'],x['lrms']) for x in dq['results']])
metrics=json.loads((r/'metrics.json').read_text());print('has_open_source_dockq=', 'open_source_dockq' in metrics)
print('required_evidence=',{x:(r/x).exists() for x in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence/raw','evidence/reference','evidence/mappings','evidence/validation.json']})