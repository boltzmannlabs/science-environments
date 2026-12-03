import sqlite3,json
c=sqlite3.connect('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3')
for sid,spec in c.execute('select id,spec from stages'):
 for o in json.loads(spec)['outputs']:
  if o['path'] in ('tslp_results/metrics.json','tslp_results/shortlist.csv','tslp_results/report.md','tslp_results/benchmark_comparison.csv','tslp_results/designed_sequences.fasta','raw/scrmsd_all.json'):
   print(sid,o['path'])
