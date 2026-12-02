from pathlib import Path
for p in [Path('results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/structures/task004_sample9_complex.pdb'),Path('results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/structures/reference_5BV7.pdb'),Path('results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/structures/rf1_d5_scfv_pdl1_model_0.cif')]:
 if p.suffix=='.pdb':
  chains=sorted({l[21] for l in p.read_text().splitlines() if l.startswith('ATOM')}); print(p,chains)
