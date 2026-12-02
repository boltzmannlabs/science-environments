import json
from pathlib import Path
base=Path('src/task_005_gal3bp_glycan_aware_interface_refinement')
for p in [base/'configs/evaluation_thresholds.json', base/'sources/source_manifest.json', base/'runs/20261110_cdrh3_boltz2_glycan_prodigy/provenance.json']:
    json.loads(p.read_text())
    print('JSON OK', p)
