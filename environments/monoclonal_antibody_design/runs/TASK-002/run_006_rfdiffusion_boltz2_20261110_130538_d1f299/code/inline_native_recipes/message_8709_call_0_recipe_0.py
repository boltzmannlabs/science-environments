import json, csv
from pathlib import Path
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
T=R/'src/task_002_pdl1_epitope_targeted_scfv_design'
for p in [T/'runs/20261110_rf_antibody_boltz2/provenance.json', T/'runs/20261110_rf_antibody_boltz2/configs/platform_job_manifest.json', R/'results/task_002_pdl1_epitope_targeted_scfv_design/evidence/validation.json', R/'results/task_002_pdl1_epitope_targeted_scfv_design/evidence/provenance.json']:
    json.load(open(p)); print('JSON OK',p.relative_to(R))
with open(T/'outputs/rfantibody_candidates.json') as f: print('GENERATED',len(json.load(f)))
with open(T/'outputs/boltz2_analysis.json') as f: print('EVALUATED',len(json.load(f)))
with open(R/'results/task_002_pdl1_epitope_targeted_scfv_design/sequences.fasta') as f: print('FASTA_HEADERS',sum(1 for x in f if x.startswith('>')))
