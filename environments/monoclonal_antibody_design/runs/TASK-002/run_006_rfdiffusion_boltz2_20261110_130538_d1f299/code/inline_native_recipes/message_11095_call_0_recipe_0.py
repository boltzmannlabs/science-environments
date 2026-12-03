from pathlib import Path
import json, csv, hashlib
root=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
run=root/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'
bench=run/'evidence/benchmark_20261111_open_source'
checks={
 'comparison': run/'evidence/benchmark_comparison.md',
 'workflow': bench/'workflow.md',
 'reference_metrics': bench/'reference_metrics/reference_metrics.json',
 'candidate_metrics': bench/'candidate_metrics.csv',
 'prodigy_ref': bench/'prodigy/reference.md',
 'freesasa_ref': bench/'freesasa/reference.md',
 'dockq_ref': bench/'dockq/reference.md',
 'foldseek_ref': bench/'foldseek/reference.md',
 'boltz2_ref': bench/'boltz2/reference.md',
 'abnumber_ref': bench/'abnumber/reference.md',
 'validation': run/'evidence/validation.json',
 'manifest': run/'evidence/mappings/path_manifest.json',
}
missing=[k for k,p in checks.items() if not p.exists()]
manifest=json.loads(checks['manifest'].read_text())
manifest_issues=[]
for a in manifest['artifacts']:
 p=root/a['canonical_path']
 if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=a['sha256']:
  manifest_issues.append(a['canonical_path'])
rows=list(csv.DictReader(checks['candidate_metrics'].open()))
ref=json.loads(checks['reference_metrics'].read_text())
print(json.dumps({'missing':missing,'manifest_issues':manifest_issues,'manifest_entries':len(manifest['artifacts']),'candidate_rows':len(rows),'reference_records':len(ref['records']),'validation_status':json.loads(checks['validation'].read_text())['validation_status'],'status':'passed' if not missing and not manifest_issues else 'failed'},indent=2))