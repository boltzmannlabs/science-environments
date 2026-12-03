from pathlib import Path
base=Path('src/task_005_gal3bp_glycan_aware_interface_refinement')
required=[
 base/'README.md', base/'approaches.md', base/'workflow.md', base/'SOURCES.md',
 base/'code/03_design_cdrh3.py', base/'code/04_prepare_struct.py', base/'code/05_interface_metrics.py',
 base/'code/06_glycan_aware.py', base/'code/07_prodigy_validate.py', base/'code/08_consolidate.py',
 base/'configs/evaluation_thresholds.json', base/'sources/source_manifest.json',
 base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/execution.md',
 base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/provenance.json',
 base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/inputs/reference/7KEW.pdb',
 base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/inputs/prepared/task005_ref_bdbv43.fasta',
 base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/inputs/prepared/task005_cand11.fasta',
 base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/inputs/prepared/task005_cand7.fasta',
 base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/inputs/prepared/task005_cand17.fasta',
]
missing=[str(p) for p in required if not p.exists()]
print('required_files', len(required))
print('missing', missing)
print('all_required_present', not missing)
