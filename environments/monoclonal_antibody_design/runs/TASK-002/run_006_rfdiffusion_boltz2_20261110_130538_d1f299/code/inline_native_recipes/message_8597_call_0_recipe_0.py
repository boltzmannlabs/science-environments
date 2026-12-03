import json, pathlib
base=pathlib.Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design')
for p in [base/'outputs/boltz2_analysis.json',base/'outputs/rfantibody_candidates.json',base/'outputs/antibody_pred_output.csv',base/'runs/20261110_rf_antibody_boltz2/provenance.json',base/'runs/20261110_rf_antibody_boltz2/configs/platform_job_manifest.json']:
    if p.suffix=='.json': json.load(open(p)); print('OK',p.relative_to(base))
print('generated',len(json.load(open(base/'outputs/rfantibody_candidates.json'))))
print('evaluated',len(json.load(open(base/'outputs/boltz2_analysis.json'))))
