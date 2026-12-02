from pathlib import Path
import json, shutil, csv, re
root=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
res=root/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'
ev=res/'evidence/benchmark_20261111_open_source'
checks={}
checks['open_source_benchmark_json']= (ev/'open_source_benchmark.json').exists()
checks['candidate_metrics_csv']= (ev/'candidate_metrics.csv').exists()
if checks['candidate_metrics_csv']:
    rows=list(csv.DictReader((ev/'candidate_metrics.csv').open()))
    checks['candidate_metric_rows']=len(rows)
    checks['candidate_metric_ids']=[r['candidate_id'] for r in rows]
    checks['prodigy_executed_rows']=sum(r['prodigy_status']=='executed' for r in rows)
    checks['freesasa_executed_rows']=sum(json.loads((ev/'open_source_benchmark.json').read_text())['candidate_results'][i]['freesasa'].get('tool_status')=='executed' for i in range(len(rows)))
checks['h5_dockq_stdout']=(ev/'raw/h5_dockq.stdout.txt').exists()
if checks['h5_dockq_stdout']:
    t=(ev/'raw/h5_dockq.stdout.txt').read_text()
    checks['dockq_total']=re.search(r'Total DockQ over (\d+) native interfaces: ([0-9.]+)',t).groups()
checks['foldseek_tsv']=(ev/'foldseek_complex.tsv').exists()
if checks['foldseek_tsv']:
    checks['foldseek_lines']=sum(1 for _ in (ev/'foldseek_complex.tsv').open())
checks['canonical_benchmark_mentions_open_source']=any(x in (res/'evidence/benchmark_comparison.md').read_text().lower() for x in ['prodigy','freesasa','dockq','foldseek'])
checks['validation_after_new_run']=json.loads((res/'evidence/validation.json').read_text())['checked_at_utc']
manifest=json.loads((res/'evidence/mappings/path_manifest.json').read_text())
checks['manifest_entries']=len(manifest.get('artifacts',[]))
checks['manifest_mentions_open_source']=any('benchmark_20261111_open_source' in a.get('canonical_path','') for a in manifest.get('artifacts',[]))
for exe in ['ialign.pl','protenix','run_alphafold','colabfold_batch','af3']:
    checks[f'which_{exe}']=shutil.which(exe)
print(json.dumps(checks,indent=2))