import json, hashlib
p='configs/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen.json'
d=json.load(open(p))
# sync stages: epitope_abgen closed; record parallel lanes + closeout
for s in d['workflow_plan']['stages']:
    if 'epitope_abgen' in s['name']:
        s['status']='closed'
        s['closure_evidence']='no output >11 h under any readable key; receipt state unknown; precedent job 6af35ed3b6700df594cdf77b same; server-side hang; superseded by agcdr_diff stage'
d['workflow_plan']['planned_not_started']=[]
d['workflow_plan']['stages'].append({'name':'end-to-end closeout per monoclonal.md (candidates/shortlist/sequences/metrics/benchmark/report/run.yaml/logs)','status':'complete','evidence':'results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/: candidates.csv (18), shortlist.csv (13), sequences.fasta (16), metrics.csv, benchmark_comparison.csv (6), report.md; src run logs/ (agent_scientist_log.md, execution_summary.md)'})
d['artifact_links'].update({
  'report':'results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/report.md',
  'candidates_csv':'results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/candidates.csv',
  'shortlist_csv':'results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/shortlist.csv',
  'sequences_fasta':'results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/sequences.fasta',
  'metrics_csv':'results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/metrics.csv',
  'benchmark_comparison_csv':'results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/benchmark_comparison.csv',
  'agent_log':'src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/logs/agent_scientist_log.md',
  'execution_summary':'src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/logs/execution_summary.md'})
d['completion_summary']['last_update']='2026-11-14T18:40:00Z'
d['completion_summary']['status']='complete'
json.dump(d, open(p,'w'), indent=2)

# run.yaml
h=hashlib.sha256(open(p,'rb').read()).hexdigest()
yf='src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/run.yaml'
open(yf,'w').write(f'''run_id: run1_epitope_abgen
task_id: task_002_pdl1_epitope_targeted_scfv_design
workflow_id: wf_epitope_abgen_cdr_backbone
status: complete
lineage:
  parent: null
  derived_from: Germinal study (trastuzumab scFv framework + PD-L1 V-domain; 5X8M pose donor; 35TL evaluation-only)
counts:
  designed: 33
  recorded_candidates: 18
  evaluated: 13
  shortlist: 13
  controls_accepted: 1
  lanes_negative: 2
  lanes_successful: 1
config:
  path: configs/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen.json
  sha256: {h}
key_results:
  h5_control: global CA RMSD 2.05 A vs 35TL (published AF3 1.25); interface recovery 21/23; ipTM 0.927
  best_candidate: t002r1_agcdr1_c5 ipTM 0.838, hotspots 41+98, epitope coverage 0.50
  closed_jobs: epitope_abgen 6af8443c9850a93adf67ca50 (server-side hang, >11 h)
''')
print('config synced; run.yaml written; sha256', h[:16])
