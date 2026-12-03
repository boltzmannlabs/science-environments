from pathlib import Path
import json, csv
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
guide=base/'SRC_AND_RESULTS_GUIDE.md'
src=base/'src/task_004_lcat_reference_fab_cdrh3_reconstruction'
res=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction'
prov=src/'runs/20261111_lcat_cdrh3_multworkflow/provenance.json'
val=res/'evidence/validation.json'
assert 'Task 004 — LCAT Reference Fab CDR-H3 Reconstruction' in guide.read_text()
json.load(open(prov)); json.load(open(val))
with open(res/'candidates.csv', newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==9 and len({r['candidate_id'] for r in rows})==9
assert len(list((src/'code').rglob('*.py')))==18
assert not list(src.rglob('__pycache__'))
print('guide_task004=present')
print('candidate_rows=',len(rows))
print('python_code_files=',len(list((src/'code').rglob('*.py'))))
print('pycache_dirs=0')
print('provenance_and_validation=json_ok')
