from pathlib import Path
import json, csv, hashlib
root=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
run=root/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'
bench=run/'evidence/benchmark_20261111_open_source'
manifest=json.loads((run/'evidence/mappings/path_manifest.json').read_text())
issues=[]
for a in manifest['artifacts']:
 p=root/a['canonical_path']
 if not p.exists(): issues.append(f'missing:{a["canonical_path"]}')
 elif hashlib.sha256(p.read_bytes()).hexdigest()!=a['sha256']: issues.append(f'hash:{a["canonical_path"]}')
rows=list(csv.DictReader((bench/'candidate_metrics.csv').open()))
ref=json.loads((bench/'reference_metrics/reference_metrics.json').read_text())
obs=json.loads((bench/'open_source_benchmark.json').read_text())
doc_paths=[run/'evidence/benchmark_comparison.md',bench/'workflow.md',bench/'prodigy/reference.md',bench/'freesasa/reference.md',bench/'dockq/reference.md',bench/'foldseek/reference.md',bench/'boltz2/reference.md',bench/'abnumber/reference.md']
print(json.dumps({'issues':issues,'manifest_entries':len(manifest['artifacts']),'candidate_rows':len(rows),'candidate_ids':[r['candidate_id'] for r in rows],'reference_records':len(ref['records']),'open_source_candidate_records':len(obs['candidate_results']),'foldseek_rows':sum(1 for _ in (bench/'foldseek_complex.tsv').open()),'docs':{str(p.relative_to(run)):p.exists() for p in doc_paths},'status':'passed' if not issues else 'failed'},indent=2))