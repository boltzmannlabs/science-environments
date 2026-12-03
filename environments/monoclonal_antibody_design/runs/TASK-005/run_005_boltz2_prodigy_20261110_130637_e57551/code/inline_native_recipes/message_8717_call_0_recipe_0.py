import csv, json
from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
src=base/'src/task_005_gal3bp_glycan_aware_interface_refinement'
run=src/'runs/20261110_cdrh3_boltz2_glycan_prodigy'
res=base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy'
checks={
 'source_readme': src/'README.md',
 'approaches': src/'approaches.md',
 'workflow': src/'workflow.md',
 'sources': src/'SOURCES.md',
 'execution': run/'execution.md',
 'provenance': run/'provenance.json',
 'result_report': res/'report.md',
 'candidates': res/'candidates.csv',
 'shortlist': res/'shortlist.csv',
 'sequences': res/'designed_sequences.fasta',
 'metrics': res/'metrics.json',
 'benchmark': res/'benchmark_comparison.csv',
 'validation': res/'evidence/validation.json',
 'structure_cand11': res/'structures/task005_cand11_complex.pdb',
 'structure_cand17': res/'structures/task005_cand17_complex.pdb',
 'structure_cand7': res/'structures/task005_cand7_complex.pdb',
}
missing=[k for k,p in checks.items() if not p.exists()]
print('missing:', missing)
for key in ['provenance','metrics','validation']:
    json.loads(checks[key].read_text())
    print('json ok:', key)
for key in ['candidates','shortlist','benchmark']:
    with checks[key].open(newline='') as f:
        rows=list(csv.DictReader(f))
    print('csv rows:', key, len(rows), 'headers:', len(rows[0]) if rows else 0)
prov=json.loads(checks['provenance'].read_text())
print('paired results path:', prov['results_dir'])
print('all required present:', not missing)
