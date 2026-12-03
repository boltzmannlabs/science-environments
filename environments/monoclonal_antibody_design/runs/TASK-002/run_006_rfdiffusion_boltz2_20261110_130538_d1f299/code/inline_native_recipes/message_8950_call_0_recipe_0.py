import json
from pathlib import Path
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/evidence')
for fn in ['antibmpnn_aar.json','cdr_generator_aar.json','agcdr_rmsd_correct.json','metrics.json','provenance.json']:
 p=R/fn; d=json.load(open(p)); print('\n',fn,type(d), (list(d)[:5] if isinstance(d,dict) else len(d)))
 if isinstance(d,dict):
  for k,v in list(d.items())[:3]: print(' ',k, type(v), str(v)[:300])
R5=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/evidence/raw')
for fn in ['task005_cdrh3_designed.json','metrics.json','provenance.json']:
 d=json.load(open(R5/fn)); print('\n5',fn,type(d),str(d)[:500])
