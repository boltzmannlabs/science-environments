from pathlib import Path
import csv, json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
f=base/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/designed_sequences.fasta'
print(f.read_text())
print('---H5---')
print((base/'src/task_002_pdl1_epitope_targeted_scfv_design/source/h5_reference.fasta').read_text())
print('---SHORTLIST---')
print((base/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/shortlist.csv').read_text())