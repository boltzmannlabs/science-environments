from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
links={
 'execution->results': base/'src/task_005_gal3bp_glycan_aware_interface_refinement/runs/20261110_cdrh3_boltz2_glycan_prodigy/../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy',
 'report->execution': base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/../../../src/task_005_gal3bp_glycan_aware_interface_refinement/runs/20261110_cdrh3_boltz2_glycan_prodigy/execution.md',
 'mapping->config': base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/evidence/mappings/../../../../../src/task_005_gal3bp_glycan_aware_interface_refinement/configs/evaluation_thresholds.json',
 'provenance->source_manifest': base/'src/task_005_gal3bp_glycan_aware_interface_refinement/runs/20261110_cdrh3_boltz2_glycan_prodigy/../../sources/source_manifest.json',
}
for name,path in links.items():
    print(name, 'OK' if path.resolve().exists() else 'MISSING', path.resolve())
