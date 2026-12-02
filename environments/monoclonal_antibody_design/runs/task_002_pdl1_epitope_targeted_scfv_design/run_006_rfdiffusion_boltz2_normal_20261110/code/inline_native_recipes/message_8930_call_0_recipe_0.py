from pathlib import Path
import csv
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
paths={
'2_root':R/'results/task_002_pdl1_epitope_targeted_scfv_design/candidates.csv',
'2_all':R/'results/task_002_pdl1_epitope_targeted_scfv_design/evidence/all_candidates.csv',
'3_root':R/'results/task_003_pd1_framework_guided_cdr_design/candidates.csv',
'3_all':R/'results/task_003_pd1_framework_guided_cdr_design/evidence/all_candidates.csv',
'4_root':R/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/candidates.csv',
'4_all':R/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/evidence/all_candidates.csv',
'5_root':R/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/candidates.csv',
'5_all':R/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/evidence/raw/all_candidates.csv',
}
for k,p in paths.items():
    with p.open(newline='') as f:
        r=csv.reader(f); rows=list(r)
    print(k, 'rows',len(rows)-1,'headers',rows[0][:8])
    print(' ids', [x[0] for x in rows[1:6]])
