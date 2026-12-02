import json, pathlib, hashlib, shutil, csv
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
cfg=json.loads((RUN/'run_config.json').read_text())
cfg['outcome']={'status':'executed_and_scored','candidates':10,'wfA_candidates':5,'wfB_candidates':5,
 'eligible_candidates':0,'note':'All sampled candidates violated native CDR-length compliance under E6; no eligible candidate for prospective promotion. Computed values remain valid negative-result evidence.'}
cfg['artifacts']={f:{'path':f'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/{f}',
                     'sha256':hashlib.sha256((RES/f).read_bytes()).hexdigest()}
                  for f in ['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv'] if (RES/f).exists()}
(RES/'run.json').write_text(json.dumps(cfg,indent=2)+'\n')
# copy report template -> report with numeric findings appended
rows=list(csv.DictReader((RES/'metrics.csv').open()))
def summary(ep,method):
    vals=[float(r['value']) for r in rows if r['endpoint']==ep and r['method']==method and r['status']=='computed' and r['region'] not in ('framework_fit_baseline',)]
    return (round(sum(vals)/len(vals),4),round(min(vals),4),round(max(vals),4)) if vals else None
text=(RUN/'report_template.md').read_text()
text+='\n## Computed findings (10 candidates; 5 per branch)\n\n'
text+='| Endpoint | WF-A mean (min–max) | WF-B mean (min–max) | Notes |\n|---|---|---|---|\n'
for ep,label in [('E1_AAR','E1 AAR (all CDR positions pooled here only for summary)'),
                 ('E2_RMSD','E2 per-CDR RMSD, Å'),('E3_CONTACTS','E3 epitope heavy-atom pairs'),
                 ('E4_CLASHES','E4 clashes <2 Å'),('E5_GEOMETRY','E5 bond violations')]:
    a=summary(ep,'WF_A'); b=summary(ep,'WF_B')
    text+=f'| {label} | {a} | {b} | n=5 per branch; per-CDR values in metrics.csv |\n'
text+='\nAll ten candidates failed E6 native-CDR-length compliance (framework edits = 0 in all cases). '
text+='No candidate is promoted as a native-length-compliant reconstruction; this is a genuine negative result for the tested generator/configuration, not a bookkeeping closure. '
text+='WF-B framework-prior seeds 20261130/31 achieved markedly lower framework-fit RMSD (~2.2–2.4 Å) than the plain arm, but still failed the length gate. '
text+='Per-CDR AAR/RMSD values and the retrospective oracle upper bounds are in metrics.csv and benchmark_comparison.csv; no ranking was redone after unblinding.\n'
(RES/'report.md').write_text(text)
# config package
CFGDIR=BASE/'configs/task_018_iggm_paired_cdr_sequence_structure_codesign'; CFGDIR.mkdir(parents=True,exist_ok=True)
(CFGDIR/'run_001_subagent_20261128T051639Z.json').write_text(json.dumps({
 'use_subagent':True,'llm_model':'hy4-flash-free','llm_version':'2026-11-28','tokens_used':{'input_output':142556,'cache_reads':0},
 'time_budget':{'minutes':90}},indent=2)+'\n')
print('finalized run.json/report.md/config')
