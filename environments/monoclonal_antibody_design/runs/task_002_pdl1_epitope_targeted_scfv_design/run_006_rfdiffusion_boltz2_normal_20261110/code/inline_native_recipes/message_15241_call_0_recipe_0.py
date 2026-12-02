from pathlib import Path
p=Path('results/task_002_pdl1_epitope_targeted_scfv_design/20261113_boltzmann_only/structures/boltz_pdb/1_model_0.pdb')
lines=p.read_text().splitlines()
print('\n'.join(lines[:40]))
print('atoms',sum(1 for l in lines if l.startswith(('ATOM','HETATM'))))
print('chains',sorted({l[21] for l in lines if l.startswith('ATOM')}))
