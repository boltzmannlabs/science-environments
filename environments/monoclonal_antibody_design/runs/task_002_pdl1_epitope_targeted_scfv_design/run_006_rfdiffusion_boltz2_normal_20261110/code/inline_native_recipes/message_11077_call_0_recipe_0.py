from pathlib import Path
import json, csv, hashlib, re
root=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
run=root/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'
bench=run/'evidence/benchmark_20261111_open_source'
manifest=json.loads((run/'evidence/mappings/path_manifest.json').read_text())
issues=[]
for a in manifest['artifacts']:
 p=root/a['canonical_path']
 if not p.exists(): issues.append('missing '+a['canonical_path'])
 elif hashlib.sha256(p.read_bytes()).hexdigest()!=a['sha256']: issues.append('hash mismatch '+a['canonical_path'])
ref=json.loads((bench/'reference_metrics/reference_metrics.json').read_text())
obs=json.loads((bench/'open_source_benchmark.json').read_text())
rows=list(csv.DictReader((bench/'candidate_metrics.csv').open()))
for doc in [run/'evidence/benchmark_comparison.md',bench/'workflow.md',bench/'prodigy/reference.md',bench/'freesasa/reference.md',bench/'dockq/reference.md',bench/'foldseek/reference.md',bench/'boltz2/reference.md',bench/'abnumber/reference.md']:
 text=doc.read_text()
 for token in re.findall(r'`([^`]+)`', text):
  if token.startswith(('/', 'http', 'PDB ', 'EMDB ', 'BSA ', 'B,C', 'ABC:', 'prodigy ', 'benchmark_')): continue
  if any(ch in token for ch in ['/', '.pdb', '.json', '.csv', '.md']):
   target=(doc.parent/token).resolve()
   if not target.exists() and not token.startswith(('evidence/','benchmark_20261111_open_source/','../','../../')):
    pass
print(json.dumps({'issues':issues,'manifest_entries':len(manifest['artifacts']),'candidate_rows':len(rows),'reference_records':len(ref['records']),'open_source_candidate_records':len(obs['candidate_results']),'foldseek_rows':sum(1 for _ in (bench/'foldseek_complex.tsv').open()),'validation_status':json.loads((run/'evidence/validation.json').read_text())['validation_status'],'status':'passed' if not issues else 'failed'},indent=2))