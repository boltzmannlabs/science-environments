import csv
from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2')
for fn in ['candidates.csv','shortlist.csv']:
    with (p/fn).open(newline='') as f:
        rows=list(csv.DictReader(f))
    print(fn, 'structure_file' in rows[0], 'rows', len(rows))
    print('first', rows[0])
print('structures', sorted(x.name for x in (p/'structures').iterdir()))
