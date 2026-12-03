from pathlib import Path
p=Path('SRC_AND_RESULTS_GUIDE.md')
s=p.read_text()
print('task005_sections=', s.count('task_005_gal3bp_glycan_aware_interface_refinement'))
print('canonical_run_present=', '20261110_cdrh3_boltz2_glycan_prodigy' in s)
