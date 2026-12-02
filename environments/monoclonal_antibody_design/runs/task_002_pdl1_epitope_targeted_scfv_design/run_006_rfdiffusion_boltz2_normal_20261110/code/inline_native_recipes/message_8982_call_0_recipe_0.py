import json
p='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/metrics.json'
d=json.load(open(p)); print(d.keys()); print(d.get('candidates',{}).keys() if isinstance(d.get('candidates'),dict) else type(d.get('candidates')))
