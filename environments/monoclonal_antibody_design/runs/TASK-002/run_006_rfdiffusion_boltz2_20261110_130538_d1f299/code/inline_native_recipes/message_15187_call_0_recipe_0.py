from pathlib import Path
p=Path('results/task_002_pdl1_epitope_targeted_scfv_design/20261113_boltzmann_only/raw/antibody_prediction_output.csv')
print(p.read_text()[:6000])
